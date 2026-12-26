<a href="https://github.com/asumovskiy"><picture><source media="(max-width: 580px)" srcset="preview/header-mobile.webp"><img width="100%" src="preview/header.webp" alt="@asumovskiy · Python и кибербезопасность · Профиль на GitHub"></picture></a>

Я **Python-разработчик**. Пишу инструменты для SOC, аудита доступа и анализа данных. В серверных проектах использую **FastAPI** и **PostgreSQL**, в настольных приложениях — **Qt**.

<p>
  <a href="https://asumovskiy.github.io/asumovskiy/"><img src="preview/go-projects.webp" height="36" alt="Все проекты"></a>&nbsp;<a href="https://asumovskiy.github.io/asumovskiy/#demo"><img src="preview/go-demo.webp" height="36" alt="Открыть демо"></a>
  <a href="https://asumovskiy.github.io/asumovskiy/#windows"><img src="preview/go-windows.webp" height="36" alt="Программы для Windows"></a>&nbsp;<a href="https://github.com/asumovskiy?tab=repositories"><img src="preview/go-code.webp" height="36" alt="Все репозитории"></a>
</p>

## [Смена](https://github.com/asumovskiy/smena) · хронология инцидента для SOC

От доставки письма до карантина вложения прошло **74 секунды**. В [учебном деле](https://asumovskiy.github.io/smena/) можно сверить время по четырём журналам, найти повторы и проверить, что известно о втором получателе.

[![Смена: журналы почты, Windows, Defender и поддержки на одной шкале. Открыть учебное дело](preview/smena.webp)](https://asumovskiy.github.io/smena/)

«Смена» обрабатывает CSV, TSV, JSONL и XML Windows локально на Python. Временный индекс SQLite связывает каждое событие с исходными записями. Из фактов, вопросов и задач собирается [сводка для следующей смены](https://asumovskiy.github.io/smena/#handover).

**[Открыть демо](https://asumovskiy.github.io/smena/)** · **[Скачать для Windows](https://github.com/asumovskiy/smena/releases/latest)** · [Разбор примера](https://github.com/asumovskiy/smena/blob/main/docs/example.md) · [Код на Python](https://github.com/asumovskiy/smena/tree/main/src/smena)

## Ещё четыре демо

<table>
  <tr>
    <td width="50%" align="center">
      <a href="https://asumovskiy.github.io/framewatch/#event-2"><img src="preview/framewatch.webp" alt="Сравнение кадров в FrameWatch"><br><strong>FrameWatch</strong></a><br>Проверка видео<br>
      <a href="https://github.com/asumovskiy/framewatch">Код</a> · <a href="https://asumovskiy.github.io/framewatch/">Демо</a>
    </td>
    <td width="50%" align="center">
      <a href="https://asumovskiy.github.io/raskroy/#example-4"><img src="preview/raskroy.webp" alt="Шесть деталей на одном листе"><br><strong>Раскрой</strong></a><br>Карта резов<br>
      <a href="https://github.com/asumovskiy/raskroy">Код</a> · <a href="https://asumovskiy.github.io/raskroy/">Демо</a>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <a href="https://asumovskiy.github.io/rampboard/"><img src="preview/rampboard.webp" alt="Расписание складских ворот в проекте «Рампа»"><br><strong>Рампа</strong></a><br>Окна для фур<br>
      <a href="https://github.com/asumovskiy/rampboard">Код</a> · <a href="https://asumovskiy.github.io/rampboard/">Демо</a>
    </td>
    <td width="50%" align="center">
      <a href="https://asumovskiy.github.io/pereval/"><img src="preview/pereval.webp" alt="Маршрут на карте рельефа в проекте «Перевал»"><br><strong>Перевал</strong></a><br>Треки GPX<br>
      <a href="https://github.com/asumovskiy/pereval">Код</a> · <a href="https://asumovskiy.github.io/pereval/">Демо</a>
    </td>
  </tr>
</table>

## Безопасность и данные на Python

**[AccessReplay](https://github.com/asumovskiy/accessreplay) · аудит доступа**\
Действовало ли разрешение на выкладку в 14:32? Сервис восстанавливает права на заданную минуту и [сравнивает две политики](https://github.com/asumovskiy/accessreplay/blob/main/docs/diff.png) на одной истории событий. [Правила принятия решений](https://github.com/asumovskiy/accessreplay/blob/main/src/accessreplay/engine.py) · [Тесты на PostgreSQL](https://github.com/asumovskiy/accessreplay/blob/main/tests/test_postgres.py)

**[LogVeil](https://github.com/asumovskiy/logveil) · подготовка логов к передаче**\
Заменяет имена пользователей и адреса в тексте, JSON и CSV. Один и тот же логин получает общий псевдоним во всех файлах одной партии, поэтому связь между событиями сохраняется. [Примеры](https://github.com/asumovskiy/logveil/tree/main/src/logveil/samples) · [Правила замены](https://github.com/asumovskiy/logveil/blob/main/src/logveil/core.py)

**[VaultTrail](https://github.com/asumovskiy/vaulttrail) · зашифрованные резервные копии**\
Возвращает один удалённый файл в отдельную папку и проверяет восстановленные данные на диске. [Скачать для Windows](https://github.com/asumovskiy/vaulttrail/releases/latest) · [Как работает восстановление](https://github.com/asumovskiy/vaulttrail/blob/main/docs/recovery.md)

**[OnceOnly](https://github.com/asumovskiy/onceonly) · повторные запросы к API**\
Что произойдёт, если сервер успел записать бронь, а клиент не получил ответ? На стенде с FastAPI и SQLite можно отправить 20 запросов с одним ключом и проверить, что бронь осталась одна. [Транзакция](https://github.com/asumovskiy/onceonly/blob/main/src/onceonly/store.py) · [Конкурентные тесты](https://github.com/asumovskiy/onceonly/blob/main/tests/test_store.py)

<details>
<summary><strong>Как устроены демо: алгоритмы, тесты и сборки</strong></summary>

- **Смена.** [Часовые пояса и поправки](https://github.com/asumovskiy/smena/blob/main/src/smena/clock.py) · [Импорт 100 000 строк](https://github.com/asumovskiy/smena/blob/main/docs/development.md) · [Формат дела](https://github.com/asumovskiy/smena/blob/main/docs/format.md)
- **FrameWatch.** На десятой секунде учебной записи замирает движение. [Детектор на Python, PyAV и OpenCV](https://github.com/asumovskiy/framewatch/blob/main/src/framewatch/detection.py) · [Разбор оператором](https://github.com/asumovskiy/framewatch/blob/main/docs/review.md) · [Скачать демо и пакет Python](https://github.com/asumovskiy/framewatch/releases/latest)
- **Раскрой.** Шесть панелей витрины занимают два листа при быстром подборе и один при точном. [Эксперимент на 300 заказах](https://github.com/asumovskiy/raskroy/blob/main/docs/algorithm.md) · [Проверка карты](https://github.com/asumovskiy/raskroy/blob/main/src/raskroy/verify.py) · [Скачать для Windows или Python](https://github.com/asumovskiy/raskroy/releases/latest)
- **Рампа.** В браузере расписание работает на PGlite. [Как Go и PostgreSQL исключают пересечения рейсов](https://github.com/asumovskiy/rampboard/blob/main/docs/design.md).
- **Перевал.** [Подготовка рельефа на Python, NumPy и SciPy](https://github.com/asumovskiy/pereval/blob/main/tools/terrain.py) · [Расчёт дистанции и набора высоты на TypeScript](https://github.com/asumovskiy/pereval/blob/main/docs/algorithm.md)

</details>

---

**[@asumovskiy](https://github.com/asumovskiy)** · [Проекты на Python](https://asumovskiy.github.io/asumovskiy/#python) · [Кибербезопасность](https://asumovskiy.github.io/asumovskiy/#security) · [Все репозитории](https://github.com/asumovskiy?tab=repositories)
