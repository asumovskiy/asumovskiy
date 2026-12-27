Пишу на **Python** и занимаюсь информационной безопасностью.

### [Смена](https://github.com/asumovskiy/smena)

В «Смене» можно сверить время по нескольким журналам и передать разбор следующему аналитику. Например, в [учебном деле](https://asumovskiy.github.io/smena/) запись о карантине вложения встречается дважды. На шкале это одно событие, а в карточке видны [обе строки исходного файла](https://github.com/asumovskiy/smena/blob/main/src/smena/examples/defender.jsonl#L2-L3).

<a href="https://asumovskiy.github.io/smena/"><picture><source media="(max-width: 900px)" srcset="preview/smena-detail.webp"><img src="preview/smena.webp" alt="Вложение в карантине через 1 минуту 14 секунд после доставки. Источник события в Defender, строки 2 и 3"></picture></a>

[Часовые пояса и поправки](https://github.com/asumovskiy/smena/blob/main/src/smena/clock.py) · [Индекс SQLite](https://github.com/asumovskiy/smena/blob/main/src/smena/case.py) · [Сводка для следующей смены](https://asumovskiy.github.io/smena/#handover)

### [AccessReplay](https://github.com/asumovskiy/accessreplay)

Сервис на FastAPI и PostgreSQL восстанавливает права доступа на заданный момент. Отсчёт срока начинается после последнего согласования. [В тесте](https://github.com/asumovskiy/accessreplay/blob/main/tests/test_engine.py#L48-L57) за микросекунду до конца срока выкладка ещё разрешена, а ровно на границе снова требует согласования.

### [Раскрой](https://github.com/asumovskiy/raskroy)

Планировщик раскроя фанеры на Python. На [заказе из шести деталей](https://asumovskiy.github.io/raskroy/#example-4) быстрый алгоритм занимает два листа. Точный поиск укладывает основание над задником и размещает весь заказ на одном листе. В [эксперименте на 300 тестовых заказах](https://github.com/asumovskiy/raskroy/blob/main/docs/algorithm.md#эксперимент) точный поиск сэкономил лист в 27 случаях.

[Все проекты](https://asumovskiy.github.io/asumovskiy/) · [Демо в браузере](https://asumovskiy.github.io/asumovskiy/#demo) · [Сборки для Windows](https://asumovskiy.github.io/asumovskiy/#windows)
