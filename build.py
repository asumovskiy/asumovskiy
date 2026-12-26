"""Собрать статическую страницу проектов в dist/ командой python build.py (3.10+)."""

from __future__ import annotations

import shutil
from dataclasses import dataclass
from html import escape
from pathlib import Path
from string import Template

ROOT = Path(__file__).resolve().parent
SITE = ROOT / "site"
DEST = ROOT / "dist"
ACCOUNT = "asumovskiy"
GITHUB = f"https://github.com/{ACCOUNT}"
PAGES = f"https://{ACCOUNT}.github.io"


@dataclass(frozen=True)
class Project:
    name: str
    repo: str
    stack: str
    task: str
    description: str
    alt: str
    detail: tuple[str, str]
    security: bool = False
    demo: str | None = None
    windows: tuple[str, str] | None = None
    release: bool = False

    @property
    def source(self) -> str:
        return f"{GITHUB}/{self.repo}"

    @property
    def preview(self) -> str:
        return "timeline" if self.repo == "smena" else self.repo

    @property
    def categories(self) -> list[str]:
        flags = {
            "all": True,
            "python": self.stack.startswith("Python"),
            "security": self.security,
            "demo": self.demo is not None,
            "windows": bool(self.windows),
        }
        return [tag for tag, include in flags.items() if include]


PROJECTS = (
    Project(
        "Смена",
        "smena",
        "Python · SQLite · WebAssembly",
        "Хронология инцидента для SOC",
        "Часы службы поддержки спешат на 42 секунды. Сверьте четыре журнала, измерьте время "
        "от доставки письма до карантина и передайте дело следующей смене.",
        "Шкала событий почты, Windows, Defender и поддержки",
        ("Открыть сводку", "#handover"),
        security=True,
        demo="",
        windows=("v0.1.0", "Smena-0.1.0-windows-x64.zip"),
    ),
    Project(
        "AccessReplay",
        "accessreplay",
        "Python · FastAPI · PostgreSQL",
        "Аудит временных прав",
        "Сервис восстанавливает доступ на конкретную минуту и показывает, как изменились бы "
        "решения при другой политике.",
        "Журнал проверок доступа и сводка решений",
        ("Устройство сервиса", "docs/design.md"),
        security=True,
    ),
    Project(
        "FrameWatch",
        "framewatch",
        "Python · PyAV · OpenCV",
        "Проверка качества видео",
        "Найдите момент, когда машины на развязке замирают. Сравните соседние кадры и отметьте "
        "сбои, которые подтвердились при просмотре.",
        "Развязка до и после потери резкости",
        ("Как работает детектор", "docs/review.md"),
        demo="#event-2",
        release=True,
    ),
    Project(
        "LogVeil",
        "logveil",
        "Python · PyQt6",
        "Подготовка логов к передаче",
        "Одинаковые имена и адреса получают общие псевдонимы в логах, JSON и CSV. Связи между "
        "записями сохраняются во всех файлах.",
        "Оригинал журнала и результат замены значений",
        ("Примеры файлов", "src/logveil/samples"),
        security=True,
    ),
    Project(
        "Раскрой",
        "raskroy",
        "Python · Pyodide",
        "Раскладка деталей на листе",
        "Быстрый расчёт размещает шесть панелей витрины на двух листах. Сравните его с точным "
        "поиском, который укладывает заказ на одном.",
        "Карта резов с размерами шести панелей",
        ("Алгоритм и замеры", "docs/algorithm.md"),
        demo="#example-4",
        windows=("v0.1.0", "Raskroy-0.1.0-windows-x64.zip"),
    ),
    Project(
        "VaultTrail",
        "vaulttrail",
        "Python · SQLite · PySide6",
        "Зашифрованные резервные копии",
        "Верните один файл из предыдущей версии в отдельную папку. Программа прочитает его с "
        "диска и проверит контрольную сумму.",
        "Архив метеостанций с четырьмя версиями каталога",
        ("Восстановление", "docs/recovery.md"),
        security=True,
        windows=("v0.1.0", "VaultTrail-0.1.0-x64-portable.zip"),
    ),
    Project(
        "OnceOnly",
        "onceonly",
        "Python · FastAPI · SQLite",
        "Повторные запросы к API",
        "Клиент повторил запрос после тайм-аута. На стенде можно проверить, почему 20 запросов "
        "с одним ключом создают только одну бронь.",
        "Двадцать запросов, один ключ, одна бронь",
        ("Транзакция", "src/onceonly/store.py"),
    ),
    Project(
        "Перевал",
        "pereval",
        "TypeScript · Vue · Python",
        "Анализ маршрутов GPX",
        "Выделите на профиле высоты спуск от гребня до ручья. Карта покажет участок маршрута, "
        "который можно сохранить отдельным треком.",
        "Горный маршрут и ориентиры на карте рельефа",
        ("Подготовка рельефа", "tools/terrain.py"),
        demo="",
    ),
    Project(
        "Рампа",
        "rampboard",
        "Go · PostgreSQL · TypeScript",
        "Расписание складских ворот",
        "Перенесите рейс и найдите свободное окно с нужным оборудованием. Демо выполняет SQL "
        "в браузере с помощью PGlite.",
        "Занятые и свободные окна на шести воротах",
        ("Бронирование", "docs/design.md"),
        demo="",
    ),
)

CATEGORIES = {
    "all": "Все",
    "python": "Python",
    "demo": "Демо",
    "security": "Кибербезопасность",
    "windows": "Windows",
}


def icon(name: str) -> str:
    return f'<svg aria-hidden="true"><use href="#{name}"/></svg>'


def action(kind: str, url: str, label: str, description: str, style: str = "") -> str:
    return (
        f'<a class="action {style}" tabindex="0" href="{escape(url)}" aria-label="{escape(description)}">'
        f"{icon(kind)}{escape(label)}</a>"
    )


def card(p: Project, featured: bool) -> str:
    actions = []
    demo = f"{PAGES}/{p.repo}/{p.demo or ''}"
    click = p.source
    target = f"{p.name} на GitHub"
    if p.demo is not None:
        target = f"Открыть демо: {p.name}"
        click = demo
        actions.append(action("play", demo, "Открыть демо", target, "primary"))
    if p.windows:
        tag, filename = p.windows
        actions.append(
            action(
                "download",
                f"{p.source}/releases/download/{tag}/{filename}",
                "Windows · ZIP",
                f"Windows · ZIP: скачать {p.name} для x64",
                "package",
            )
        )
    elif p.release:
        actions.append(
            action("download", f"{p.source}/releases/latest", "Скачать", f"Скачать {p.name}")
        )
    code = "Код" if actions else "Код на GitHub"
    actions.append(action("code", p.source, code, f"{code}: {p.name}", "source"))
    more, path = p.detail
    if path.startswith("#"):
        detail = f"{PAGES}/{p.repo}/{path}"
    else:
        view = "blob" if "." in path else "tree"
        detail = f"{p.source}/{view}/main/{path}"
    docs = f'<a tabindex="0" href="{escape(detail)}">{escape(more)}{icon("arrow")}</a>'
    if p.windows:
        docs += (
            f'<a tabindex="0" href="{p.source}/releases/tag/{p.windows[0]}">'
            f"Выпуск {p.windows[0]}{icon('arrow')}</a>"
        )
    loading = 'fetchpriority="high"' if featured else 'loading="lazy"'
    return f"""
    <article class="project{" featured" if featured else ""}" data-tags="{" ".join(p.categories)}">
      <a class="screen" href="{click}" aria-label="{escape(target)}">
        <img src="preview/{p.preview}.webp" alt="{escape(p.alt)}" {loading} width="640" height="400">
      </a>
      <div class="content">
        <div class="stack">{escape(p.stack)}</div>
        <h2><a href="{p.source}">{escape(p.name)}</a></h2>
        <h3>{escape(p.task)}</h3>
        <p>{escape(p.description)}</p>
        <div class="actions">{"".join(actions)}</div>
        <div class="docs">{docs}</div>
      </div>
    </article>"""


def render() -> str:
    tabs = []
    for tag, label in CATEGORIES.items():
        total = sum(tag in project.categories for project in PROJECTS)
        tabs.append(f'<a tabindex="0" href="#{tag}">{label}<span>{total}</span></a>')
    return Template((SITE / "index.html").read_text("utf8")).substitute(
        filters="\n".join(tabs),
        cards="\n".join(card(p, i == 0) for i, p in enumerate(PROJECTS)),
        github=GITHUB,
        account=ACCOUNT,
        url=f"{PAGES}/{ACCOUNT}/",
    )


def build() -> None:
    readme = (ROOT / "README.md").read_text("utf8")
    if len({p.repo for p in PROJECTS}) != len(PROJECTS):
        raise ValueError("Повторяется репозиторий")
    files = (
        SITE / "style.css",
        SITE / "app.js",
        SITE / "mark.svg",
        SITE / "fonts" / "Golos-LICENSE.txt",
        SITE / "fonts" / "golos-text-cyrillic-wght-normal.woff2",
        SITE / "fonts" / "golos-text-latin-wght-normal.woff2",
    )
    previews = {"waves", "header", *(p.preview for p in PROJECTS)}
    for p in PROJECTS:
        if p.source not in readme:
            raise ValueError(f"В README нет ссылки на {p.repo}")
    html = render()
    if DEST.exists():
        shutil.rmtree(DEST)
    (DEST / "preview").mkdir(parents=True)
    for name in sorted(previews):
        shutil.copyfile(ROOT / "preview" / f"{name}.webp", DEST / "preview" / f"{name}.webp")
    for path in files:
        target = DEST / path.relative_to(SITE)
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(path, target)
    (DEST / "index.html").write_text(html, encoding="utf8", newline="\n")
    print(f"Готово: {len(PROJECTS)} проектов, {len(previews)} изображений")


if __name__ == "__main__":
    build()
