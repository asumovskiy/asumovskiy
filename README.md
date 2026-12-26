# Python-разработчик · @asumovskiy

Пишу сервисы на **Python, FastAPI и PostgreSQL**, настольные приложения на **Qt** и инструменты для обработки данных. В проектах ниже можно проверить, как система ведёт себя при сбоях: клиент повторяет запрос, процесс прерывается во время записи или доступ истекает посреди операции.

## Проекты на Python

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

## Открыть в браузере

- **[Рампа](https://asumovskiy.github.io/rampboard/)** — расписание складских ворот. Перенесите рейс и подберите свободное окно. Демо выполняет SQL в браузере через PGlite. В [серверной версии](https://github.com/asumovskiy/rampboard) работают Go, PostgreSQL и обновления по SSE.
- **[Перевал](https://asumovskiy.github.io/pereval/)** — анализ маршрутов GPX. Выделите участок на профиле высоты и сохраните его отдельным треком. [Рельеф](https://github.com/asumovskiy/pereval/blob/main/tools/terrain.py) подготовлен на Python с NumPy, SciPy и Pillow. [Интерфейс](https://github.com/asumovskiy/pereval) — Vue и TypeScript.
