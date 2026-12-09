## Структура репозитория

```text
data_science_coursework/
├── README.md
├── .gitignore
├── Курсовая работа (тз) .docx
├── Журнал работ.md
├── emotion-recognition/
│   ├── eda.ipynb                     # EDA текстов
│   └── data/
│       └── train-00000-of-00001.parquet    # Исходники текстов
└── enrichment/
    ├── sources.md                    # Источники данных
    ├── codebook.md                   # Правила разметки
    └── agreement.ipynb               # Сравнение аннотаций V и K

Google Диск/                         # Внешнее хранилище, условное обозначение
├── text-dataset/
│   └── train-00000-of-00001.parquet  # Копия файла из emotion-recognition/data/
├── enrichment/                      # Данные обогащения и разметка
│   ├── enrichment-photo/
│   │   ├── label-config.xml
│   │   ├── label_studio_to_dota.py
│   │   ├── enrichment-results-dota-v/ # Экспорт Label Studio и DOTA TXT
│   │   ├── enrichment-results-dota-k/ # Экспорт Label Studio и DOTA TXT
│   │   └── data/
│   │       ├── plane/                # Файлы обогащения
│   │       ├── ship/
│   │       └── tennis-court/
│   └── enrichment-text/
│       ├── label-config.xml
│       ├── enrichment-text-results-v.json
│       ├── enrichment-text-results-k.json
│       └── data/
│           ├── source.json           # GoEmotions с исходными метками
│           ├── label_studio.json     # Задания без меток
│           └── hide_labels.py
└── synthetics/                       # Синтетические данные
    └── images-dota/
        ├── planes/
        ├── ships/
        ├── storage-tanks/
        └── tennis-courts/
```

## Данные

Каталоги `enrichment/enrichment-photo/`, `enrichment/enrichment-text/` и `synthetics/` целиком исключены из Git и доступны на Google Диске. В `enrichment/` остаются `codebook.md`, `agreement.ipynb` и `sources.md`. Журнал работ расположен в корне репозитория.

Исходники и разметка обогащения и синтетики доступны на [Google Диске](https://drive.google.com/drive/folders/16-iE-jhsCjpNjNAjkIP-RiyXmRPzL8LK?usp=sharing).

В корне Google Диска также находится папка `text-dataset/` с копией файла `emotion-recognition/data/train-00000-of-00001.parquet` из репозитория.
