"""Create Label Studio tasks containing only IDs and texts."""

import argparse
import json
import random
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    if args.source.resolve() == args.destination.resolve():
        parser.error("Source and destination must be different files")

    rows = json.loads(args.source.read_text(encoding="utf-8-sig"))
    tasks = [{"data": {"id": row["id"], "text": row["text"]}} for row in rows]
    random.Random(42).shuffle(tasks)
    args.destination.write_text(
        json.dumps(tasks, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()
