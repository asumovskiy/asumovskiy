# Python-разработчик · @asumovskiy

Пишу сервисы на **Python, FastAPI и PostgreSQL**, настольные приложения на **Qt** и инструменты для обработки данных. Особенно интересны задачи, где результат можно проверить независимо: воспроизвести раскрой по списку резов, восстановить права на момент запроса или сравнить файлы после восстановления из копии.

### Попробовать в браузере

| [Раскрой](https://asumovskiy.github.io/raskroy/) | [Рампа](https://asumovskiy.github.io/rampboard/) | [Перевал](https://asumovskiy.github.io/pereval/) |
| :---: | :---: | :---: |
| [![Открыть карту раскроя листа](preview/raskroy.webp)](https://asumovskiy.github.io/raskroy/) | [![Открыть расписание склада](preview/rampboard.webp)](https://asumovskiy.github.io/rampboard/) | [![Открыть маршрут на карте](preview/pereval.webp)](https://asumovskiy.github.io/pereval/) |
| Расход материала | Расписание ворот | Анализ GPX |

## Проекты на Python

### [Раскрой](https://github.com/asumovskiy/raskroy) — оптимизация раскроя листовых материалов

В [примере с витриной](https://asumovskiy.github.io/raskroy/#example-4) быстрый подбор размещает шесть панелей на двух листах. Точный поиск по подмножествам укладывает их на одном. Нажмите «Сравнить варианты», чтобы посмотреть обе карты. Отдельный модуль воспроизводит резы и проверяет размеры, повороты и баланс площадей. Один и тот же Python-код работает в консоли, локальном приложении и браузере через Pyodide.

[Алгоритм и эксперимент на 300 заказах](https://github.com/asumovskiy/raskroy/blob/main/docs/algorithm.md) · [Точный поиск](https://github.com/asumovskiy/raskroy/blob/main/src/raskroy/exact.py) · [Проверка карты](https://github.com/asumovskiy/raskroy/blob/main/src/raskroy/verify.py) · [Скачать для Windows или Python](https://github.com/asumovskiy/raskroy/releases/latest)

### [AccessReplay](https://github.com/asumovskiy/accessreplay) — аудит временных прав

У сотрудника было 45 минут на выкладку. Действовало ли разрешение в 14:32? Сервис восстанавливает состояние на заданный момент и показывает, какие решения изменились бы при другой политике. В основе — журнал событий PostgreSQL, контрольные точки и фоновый обработчик очереди.

[Правила принятия решений](https://github.com/asumovskiy/accessreplay/blob/main/src/accessreplay/engine.py) · [Тесты на PostgreSQL](https://github.com/asumovskiy/accessreplay/blob/main/tests/test_postgres.py) · [Интерфейс](https://github.com/asumovskiy/accessreplay/blob/main/docs/dashboard.png)

### [VaultTrail](https://github.com/asumovskiy/vaulttrail) — резервные копии с проверкой восстановления

Можно вернуть один файл из старой версии и сохранить текущие изменения. Повторяющиеся блоки занимают место один раз. Перед выдачей восстановленной папки программа заново читает файлы с диска. Один модуль хранения используют консольная версия и приложение на PySide6.

[Скачать для Windows](https://github.com/asumovskiy/vaulttrail/releases/latest) · [Восстановление файлов](https://github.com/asumovskiy/vaulttrail/blob/main/src/vaulttrail/restore.py) · [Проверки между Windows и Linux](https://github.com/asumovskiy/vaulttrail/actions/workflows/tests.yml)

### Ещё три задачи

| Проект | Что можно проверить |
| --- | --- |
| [OnceOnly](https://github.com/asumovskiy/onceonly) · FastAPI, SQLite | Отправить 20 запросов с одним ключом и увидеть в журнале одну бронь. В [тестах](https://github.com/asumovskiy/onceonly/blob/main/tests/test_store.py) есть конкурирующие процессы и откат при ошибке записи. |
| [FrameWatch](https://github.com/asumovskiy/framewatch) · OpenCV, PyAV, PyQt6 | Найти четыре заранее внесённых дефекта видеозаписи и [сравнить кадры](https://github.com/asumovskiy/framewatch/blob/main/docs/compare.png) до и во время сбоя. |
| [LogVeil](https://github.com/asumovskiy/logveil) · стандартная библиотека Python, PyQt6 | Заменить персональные данные в логе, JSON и CSV, сохранив связи между событиями во всех трёх файлах. [Правила обработки](https://github.com/asumovskiy/logveil/blob/main/src/logveil/core.py). |

## Проекты на Go и TypeScript

- **[Рампа](https://asumovskiy.github.io/rampboard/)** — расписание складских ворот. Перенесите рейс и подберите свободное окно. Демо выполняет SQL в браузере через PGlite. В [серверной версии](https://github.com/asumovskiy/rampboard) работают Go, PostgreSQL и обновления по SSE.
- **[Перевал](https://asumovskiy.github.io/pereval/)** — анализ маршрутов GPX. Выделите участок на профиле высоты и сохраните его отдельным треком. [Рельеф](https://github.com/asumovskiy/pereval/blob/main/tools/terrain.py) подготовлен на Python с NumPy, SciPy и Pillow. [Интерфейс](https://github.com/asumovskiy/pereval) — Vue и TypeScript.
