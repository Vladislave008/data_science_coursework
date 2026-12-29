## Структура репозитория

```text
data_science_coursework/
├── README.md
├── .gitignore
├── Курсовая работа (тз) .docx
├── Журнал работ.md
├── coursework_v2.pdf                # Отчёт о курсовой работе
├── emotion-recognition/
│   ├── eda.ipynb                     # EDA текстов
│   └── data/
│       └── train-00000-of-00001.parquet    # Исходники текстов
├── enrichment/
│   ├── sources.md                    # Источники данных
│   ├── codebook.md                   # Правила разметки
│   └── agreement.ipynb               # Согласие V и K: снимки и все 300 текстов
└── synthetics/
    ├── fid-perplexity.ipynb          # FID изображений и перплексия GPT-2 для текстов
    └── reference/                   # Реальные примеры для оценки синтетики
        ├── manifest.json            # Происхождение и состав эталонных данных
        ├── images/                  # По 50 изображений для пяти классов
        └── text/
            └── emotion_unsplit.parquet # Исходный корпус Emotion для расчёта PPL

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
    ├── images-dota/                  # Синтетические снимки CC-Diff
    │   ├── planes/
    │   ├── ships/
    │   ├── storage-tanks/
    │   ├── swimming-pools/
    │   └── tennis-courts/
    └── text-emotion/                 # Синтетические тексты Qwen3-4B-Instruct-2507
        ├── emotion-qwen3-pilot-kaggle_v1.ipynb
        ├── emotion-qwen3-pilot-kaggle_v2.ipynb
        ├── emotion-qwen3-pilot-kaggle_v3.ipynb
        ├── emotion-qwen3-main-20000-kaggle.ipynb
        ├── emotion_qwen3_pilot_v1/    # Проба: 300 текстов, данные и отчёты оценки
        ├── emotion_qwen3_pilot_v2/    # Проба: 300 текстов, данные и отчёты оценки
        ├── emotion_qwen3_pilot_v3/    # Проба: 300 текстов, данные и аудит тегов
        └── emotion_qwen3_main_20000/
            └── emotion_qwen3_main_20000/
                ├── texts.jsonl      # Тексты, метки и теги: 20 000 записей
                ├── results.csv      # Табличная выгрузка с техническими флагами
                ├── chunks/          # 39 JSONL-блоков по 512 записей и один на 32
                ├── topics.json      # Канонические ситуации и варианты тегов
                ├── topic_frequencies.csv
                ├── tag_decisions.jsonl   # Решения по объединению тегов
                ├── summary.json     # Сводка состава и технических проверок
                ├── generation_report.json # Статистика генерации
                └── review_prompt_ru.txt   # Критерии последующей оценки LLM
```

## Данные
Исходники, результаты и разметка обогащения и синтетики доступны на [Google Диске](https://drive.google.com/drive/folders/16-iE-jhsCjpNjNAjkIP-RiyXmRPzL8LK?usp=sharing).

В корне Google Диска также находится папка `text-dataset/` с копией файла `emotion-recognition/data/train-00000-of-00001.parquet` из репозитория.

## Текстовая синтетика

В `synthetics/text-emotion/` сохранены три пилотные партии по 300 текстов и основная партия из 20 000 английских реплик. Ноутбуки содержат алгоритм генерации, промпты и параметры запуска. Пилотные папки содержат вложенную одноимённую папку с данными, сводками, статистикой генерации и каталогом `llm_review_2026-12-13/` с отчётами оценки; у v3 также сохранён аудит объединения тегов.

Для обучения из основной партии используются поля `text` и `requested_label` в `texts.jsonl` или `results.csv`. Метки соответствуют классам исходного датасета: `sadness` — 3334 записи, `joy` — 3334, `love`, `anger`, `fear`, `surprise` — по 3333. Теги ситуаций и служебные поля не включаются во вход классификатора. Это кандидаты с заданными генератору метками; перед обучением нужно обработать пустые тексты, повторы и конфликтующие метки.

## Метрики качества синтетики

В [synthetics/fid-perplexity.ipynb](synthetics/fid-perplexity.ipynb) сохранены код и результаты оценки изображений и текстов:

- FID в представлении torchvision InceptionV3 по пяти классам и объединённому набору: по 50 реальных и 1000 синтетических изображений на класс.
- Сравнение real–real и real–synth на выборках 25 vs 25; для real–synth — среднее и стандартное отклонение пяти повторов.
- Перплексия GPT-2 для оригинального корпуса Emotion, основной синтетики и трёх пилотных партий: исходный текст (`raw`) и нормализованный (`norm`), общие и поклассовые показатели.
- Таблицы и графики результатов в выводах ячеек.

Для запуска в Google Colab используются GPU и папка `synthetics`, содержащая `reference/`, `images-dota/` и `text-emotion/`. Происхождение реальных примеров описано в `synthetics/reference/manifest.json`.
