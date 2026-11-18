# Источники данных

## Снимки

**USDA National Agriculture Imagery Program (NAIP)**, аэрофотосъёмка в естественных цветах. Поставщик снимков - USDA. Выгрузка фрагментов - USGS The National Map.

- [Сервис USGS NAIP Imagery](https://imagery.nationalmap.gov/arcgis/rest/services/USGSNAIPImagery/ImageServer)
- [API выгрузки Export Image](https://imagery.nationalmap.gov/arcgis/rest/services/USGSNAIPImagery/ImageServer/exportImage)

- [Запись USDA в каталоге Data.gov](https://catalog.data.gov/dataset/national-agriculture-imagery-program-naip-imagery)

**Условия использования снимков** - общественное достояние США (public domain). USGS указывает этот статус в описании сервиса, USDA указывает его в метаданных каталога.

**Дата обращения к источнику** - 11 ноября 2026 г.

- Теннисные корты искали по координатам OpenStreetMap. Картографические данные принадлежат участникам OpenStreetMap и распространяются по ODbL. Изображения получены из NAIP. [Условия OpenStreetMap](https://www.openstreetmap.org/copyright)

- Исходные снимки и аннотации DOTA распространяются на отдельных условиях. Авторы разрешают академическое использование. [Условия DOTA](https://captain-whu.github.io/DOTA/dataset.html)

## Тексты

**Базовый датасет - DAIR.AI Emotion**, конфигурация `unsplit`. Англоязычные тексты с одной из шести меток - `sadness`, `joy`, `love`, `anger`, `fear`, `surprise`. В карточке Hugging Face лицензия указана как `other`. [Карточка Emotion](https://huggingface.co/datasets/dair-ai/emotion) · [Версия unsplit](https://huggingface.co/datasets/dair-ai/emotion/viewer/unsplit/train)

**Источник обогащения - GoEmotions от Google Research**, конфигурация `simplified`, раздел `train`. Дата обращения - 14 ноября 2026 г. Лицензия - **Apache License 2.0**. [Карточка GoEmotions и лицензия](https://huggingface.co/datasets/google-research-datasets/go_emotions#licensing-information) · [Исходный Parquet](https://huggingface.co/datasets/google-research-datasets/go_emotions/blob/main/simplified/train-00000-of-00001.parquet)

Из GoEmotions отобраны 300 комментариев Reddit длиной до 280 символов, по 50 на каждую из шести эмоций базового корпуса. У каждого комментария одна исходная метка. Дубли внутри подборки и совпадения с базовым корпусом исключены после нормализации регистра, пробелов и пунктуации.

В `source.json` сохранены тексты, ID и исходные метки. Для импорта в Label Studio скрипт `hide_labels.py` создаёт `label_studio.json` только с полями `data.id` и `data.text`.
