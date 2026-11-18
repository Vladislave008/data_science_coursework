## Структура репозитория

```text
├── Курсовая работа (тз) .docx
├── emotion-recognition/
│   ├── eda.ipynb                     # EDA текстов
│   └── data/
│       └── train-00000-of-00001.parquet    # Исходники текстов
└── enrichment/
    ├── Журнал работ.md
    ├── sources.md                    # Источники данных
    ├── codebook.md                   # Правила разметки
    ├── agreement.ipynb               # Сравнение аннотаций V и K
    ├── enrichment-photo/
    │   ├── label-config.xml
    │   ├── enrichment-results-dota-v/ # Экспорт Label Studio и DOTA TXT
    │   ├── enrichment-results-dota-k/ # Экспорт Label Studio и DOTA TXT
    │   ├── label_studio_to_dota.py
    │   └── data/
    │       ├── plane/ # Файлы обогащения
    │       ├── ship/
    │       └── tennis-court/
    └── enrichment-text/
        ├── label-config.xml
        ├── enrichment-text-results-v.json
        ├── enrichment-text-results-k.json
        └── data/
            ├── source.json           # GoEmotions с исходными метками
            ├── label_studio.json     # Задания без меток
            └── hide_labels.py
```
