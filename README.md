# Python-разработчик · @asumovskiy

Пишу сервисы на **Python, FastAPI и PostgreSQL**, настольные приложения на **Qt** и инструменты для обработки данных. В проектах ниже можно проверить, поместятся ли детали на одном листе, когда зависла камера и у кого был доступ к сервису в конкретную минуту.

## Попробовать в браузере

<table>
  <tr>
    <td width="50%" align="center">
      <a href="https://asumovskiy.github.io/raskroy/"><img src="preview/raskroy.webp" alt="Детали с размерами на одном листе"><br><strong>Раскрой</strong></a><br>Карта резов
    </td>
    <td width="50%" align="center">
      <a href="https://asumovskiy.github.io/framewatch/"><img src="preview/framewatch.webp" alt="Сравнение кадров до и во время размытия"><br><strong>FrameWatch</strong></a><br>Разбор видео
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <a href="https://asumovskiy.github.io/rampboard/"><img src="preview/rampboard.webp" alt="Расписание складских ворот"><br><strong>Рампа</strong></a><br>Окна для фур
    </td>
    <td width="50%" align="center">
      <a href="https://asumovskiy.github.io/pereval/"><img src="preview/pereval.webp" alt="Пеший маршрут на карте рельефа"><br><strong>Перевал</strong></a><br>Треки GPX
    </td>
  </tr>
</table>

## Проекты на Python

### [Раскрой](https://github.com/asumovskiy/raskroy) — оптимизация раскроя листовых материалов

В [примере с витриной](https://asumovskiy.github.io/raskroy/#example-4) быстрый подбор размещает шесть панелей на двух листах. Точный поиск по подмножествам укладывает их на одном. Нажмите «Сравнить варианты», чтобы посмотреть обе карты. Отдельный модуль воспроизводит резы и проверяет размеры, повороты и баланс площадей. Расчётный модуль на Python работает в консоли, локальном приложении и браузере через Pyodide.

[Алгоритм и эксперимент на 300 заказах](https://github.com/asumovskiy/raskroy/blob/main/docs/algorithm.md) · [Точный поиск](https://github.com/asumovskiy/raskroy/blob/main/src/raskroy/exact.py) · [Проверка карты](https://github.com/asumovskiy/raskroy/blob/main/src/raskroy/verify.py) · [Скачать для Windows или Python](https://github.com/asumovskiy/raskroy/releases/latest)

### [FrameWatch](https://github.com/asumovskiy/framewatch) — проверка качества видео

На десятой секунде [учебной записи](https://asumovskiy.github.io/framewatch/#event-2) машины на развязке замирают. Включите повтор и посмотрите, как меняется график движения. Детектор на Python, PyAV и OpenCV находит четыре вида сбоев. Оператор может проверить каждый фрагмент, а затем передать решения из браузера обратно в Python. Свои записи можно разбирать локально в приложении на PyQt6 или из командной строки.

[Детектор](https://github.com/asumovskiy/framewatch/blob/main/src/framewatch/detection.py) · [Как устроена проверка](https://github.com/asumovskiy/framewatch/blob/main/docs/review.md) · [Скачать демо или пакет Python](https://github.com/asumovskiy/framewatch/releases/latest)

### [AccessReplay](https://github.com/asumovskiy/accessreplay) — аудит временных прав

У сотрудника было 45 минут на выкладку. Действовало ли разрешение в 14:32? Сервис восстанавливает состояние на заданный момент и показывает, какие решения изменились бы при другой политике. В основе — журнал событий PostgreSQL, контрольные точки и фоновый обработчик очереди.

[Правила принятия решений](https://github.com/asumovskiy/accessreplay/blob/main/src/accessreplay/engine.py) · [Тесты на PostgreSQL](https://github.com/asumovskiy/accessreplay/blob/main/tests/test_postgres.py) · [Интерфейс](https://github.com/asumovskiy/accessreplay/blob/main/docs/dashboard.png)

### [VaultTrail](https://github.com/asumovskiy/vaulttrail) — резервные копии с проверкой восстановления

Можно вернуть один файл из старой версии и сохранить текущие изменения. Повторяющиеся блоки занимают место один раз. Перед выдачей восстановленной папки программа заново читает файлы с диска. Один модуль хранения используют консольная версия и приложение на PySide6.

[Скачать для Windows](https://github.com/asumovskiy/vaulttrail/releases/latest) · [Восстановление файлов](https://github.com/asumovskiy/vaulttrail/blob/main/src/vaulttrail/restore.py) · [Проверки между Windows и Linux](https://github.com/asumovskiy/vaulttrail/actions/workflows/tests.yml)

### Ещё два проекта на Python

- **[OnceOnly](https://github.com/asumovskiy/onceonly)** · FastAPI, SQLite. Отправьте 20 запросов с одним ключом и проверьте, что в журнале появилась одна бронь. В [тестах](https://github.com/asumovskiy/onceonly/blob/main/tests/test_store.py) есть конкурирующие процессы и откат при ошибке записи.
- **[LogVeil](https://github.com/asumovskiy/logveil)** · стандартная библиотека Python, PyQt6. Замените персональные данные в логе, JSON и CSV, сохранив связи между событиями во всех трёх файлах. [Правила обработки](https://github.com/asumovskiy/logveil/blob/main/src/logveil/core.py).

## Проекты на Go и TypeScript

- **[Рампа](https://asumovskiy.github.io/rampboard/)** — расписание складских ворот. Перенесите рейс и подберите свободное окно. Демо выполняет SQL в браузере через PGlite. В [серверной версии](https://github.com/asumovskiy/rampboard) работают Go, PostgreSQL и обновления по SSE.
- **[Перевал](https://asumovskiy.github.io/pereval/)** — анализ маршрутов GPX. Выделите участок на профиле высоты и сохраните его отдельным треком. [Рельеф](https://github.com/asumovskiy/pereval/blob/main/tools/terrain.py) подготовлен на Python с NumPy, SciPy и Pillow. [Интерфейс](https://github.com/asumovskiy/pereval) — Vue и TypeScript.
