import argparse
import json
import math
import re
import sys
from itertools import combinations
from pathlib import Path
from urllib.parse import unquote, urlsplit


def clip_edge(points, axis, limit, direction):
    clipped = []
    for start, end in zip(points[-1:] + points[:-1], points):
        start_inside = direction * (start[axis] - limit) >= 0
        end_inside = direction * (end[axis] - limit) >= 0
        if start_inside != end_inside:
            fraction = (limit - start[axis]) / (end[axis] - start[axis])
            intersection = list(start)
            intersection[axis] = limit
            other = 1 - axis
            intersection[other] += fraction * (end[other] - start[other])
            clipped.append(tuple(intersection))
        if end_inside:
            clipped.append(end)
    return clipped


def area(points):
    return abs(sum(
        x1 * y2 - x2 * y1
        for (x1, y1), (x2, y2) in zip(points, points[1:] + points[:1])
    )) / 2


def dota_corners(result):
    value = result["value"]
    width, height = result["original_width"], result["original_height"]
    if result.get("image_rotation", 0):
        raise ValueError("Поворот всего изображения не поддерживается")
    x = value["x"] * width / 100
    y = value["y"] * height / 100
    w = value["width"] * width / 100
    h = value["height"] * height / 100
    angle = math.radians(value.get("rotation", 0))
    if not all(map(math.isfinite, (x, y, w, h, angle))) or min(w, h) <= 0:
        raise ValueError("Некорректная геометрия рамки")
    c, s = math.cos(angle), math.sin(angle)
    points = [(x + u * c - v * s, y + u * s + v * c)
              for u, v in ((0, 0), (w, 0), (w, h), (0, h))]
    for axis, limit, direction in ((0, 0, 1), (0, width, -1),
                                   (1, 0, 1), (1, height, -1)):
        points = clip_edge(points, axis, limit, direction)
    points = list(dict.fromkeys((round(x, 6), round(y, 6)) for x, y in points))
    if len(points) < 3 or area(points) == 0:
        return []
    if len(points) == 3:
        # Split one edge to preserve the clipped triangle in four-point DOTA format.
        a, b = points[:2]
        points.insert(1, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2))
    elif len(points) > 4:
        # Keep the largest inscribed quadrilateral in clockwise order.
        points = max(combinations(points, 4), key=area)
    return points


def convert(source, destination):
    tasks = json.loads(source.read_text(encoding="utf-8-sig"))
    labels = {}
    discarded = 0
    unlabeled = 0
    for task in tasks:
        url_path = unquote(urlsplit(task["data"]["image"]).path)
        if not url_path and task.get("file_upload"):
            url_path = task["file_upload"]
        filename = Path(url_path).name
        if url_path.startswith("/data/upload/") or filename == task.get("file_upload"):
            filename = re.sub(r"^[0-9a-fA-F]{8}-", "", filename)
        stem = Path(filename).stem
        if not stem or stem in labels:
            raise ValueError(f"Пустое или повторяющееся имя снимка: {filename!r}")
        annotations = [a for a in task["annotations"] if not a.get("was_cancelled")]
        if len(annotations) != 1:
            raise ValueError(f"{filename}: нужна одна сохранённая аннотация")
        results = annotations[0]["result"]
        difficult_ids = {
            r["id"] for r in results
            if r["type"] == "choices" and r["from_name"] == "difficult"
            and r["value"].get("choices")
        }
        lines = []
        for result in results:
            if result["type"] != "rectanglelabels":
                continue
            classes = result["value"].get("rectanglelabels")
            if not classes:
                unlabeled += 1
                print(f"{filename}: рамка {result['id']} без класса пропущена", file=sys.stderr)
                continue
            if len(classes) != 1:
                raise ValueError(f"{filename}: у рамки {result['id']} несколько классов")
            points = dota_corners(result)
            if not points:
                discarded += 1
                continue
            label, = classes
            coords = " ".join(f"{coord:.6f}".rstrip("0").rstrip(".")
                              for point in points for coord in point)
            difficult = int(result["id"] in difficult_ids)
            lines.append(f"{coords} {label.replace(' ', '-')} {difficult}\n")
        labels[stem] = lines
    destination.mkdir(parents=True, exist_ok=True)
    for stem, lines in labels.items():
        (destination / f"{stem}.txt").write_text("".join(lines), encoding="utf-8")
    print(f"TXT: {len(labels)}, объектов: {sum(map(len, labels.values()))}, "
          f"без класса: {unlabeled}, без видимой области: {discarded}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Convert Label Studio JSON to DOTA TXT")
    parser.add_argument("source", type=Path)
    parser.add_argument("destination", type=Path, help="Output directory for per-image TXT files")
    args = parser.parse_args()
    convert(args.source, args.destination)
