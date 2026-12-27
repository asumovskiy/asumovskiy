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
        "Python · SQLite · Pyodide",
        "Хронология инцидента для SOC",
        "В учебном деле почтовый сервер записал время по Москве, Windows использовала UTC, а часы службы поддержки спешили на 42 секунды. "
        "«Смена» приводит записи из четырёх журналов к одному времени и сохраняет номера строк. "
        "К событиям можно добавить заметки для следующей смены.",
        "В карточке карантина видны две исходные строки Defender и интервал от доставки письма",
        ("Сводка по делу", "#handover"),
        security=True,
        demo="",
        windows=("v0.1.1", "Smena-0.1.1-windows-x64.zip"),
    ),
    Project(
        "AccessReplay",
        "accessreplay",
        "Python · FastAPI · PostgreSQL",
        "Аудит временных прав",
        "Восстанавливает доступ на момент проверки. Новые правила можно применить к старому "
        "журналу и увидеть, какие решения изменились бы.",
        "Последние заявки, проверки за сутки и правила доступа",
        ("Правила доступа", "src/accessreplay/engine.py"),
        security=True,
    ),
    Project(
        "Раскрой",
        "raskroy",
        "Python · Pyodide",
        "Карта раскроя фанеры",
        "Для шести деталей витрины быстрый алгоритм берёт два листа, точный обходится одним. "
        "Отдельная проверка воспроизводит каждый рез по порядку.",
        "Шесть деталей витрины на одном листе с размерами и отметками поворота",
        ("Сравнение алгоритмов", "docs/algorithm.md"),
        demo="#example-4",
        windows=("v0.1.1", "Raskroy-0.1.1-windows-x64.zip"),
    ),
    Project(
        "FrameWatch",
        "framewatch",
        "Python · PyAV · OpenCV",
        "Проверка видеозаписей",
        "Отмечает зависания, размытие и перепады яркости. В плеере можно сравнить кадры до сбоя "
        "и во время него, а затем сохранить свои отметки.",
        "Сравнение кадров развязки до и во время размытия",
        ("Детектор", "src/framewatch/detection.py"),
        demo="",
        release=True,
    ),
    Project(
        "Рампа",
        "rampboard",
        "Go · PostgreSQL · TypeScript",
        "Расписание складских ворот",
        "PostgreSQL не даст занять одни ворота или одну машину дважды в одно время. Демо "
        "запускает те же SQL-запросы в браузере через PGlite.",
        "Смена диспетчера с рейсами у шести ворот",
        ("Бронирование", "docs/design.md"),
        demo="",
    ),
    Project(
        "Перевал",
        "pereval",
        "TypeScript · Vue · Python",
        "Редактор треков GPX",
        "Выделенный на профиле высоты участок можно сохранить отдельным треком. Время и "
        "координаты обрабатываются в браузере.",
        "Маршрут и ориентиры на карте рельефа Приэльбрусья",
        ("Расчёт дистанции", "docs/algorithm.md"),
        demo="",
    ),
    Project(
        "LogVeil",
        "logveil",
        "Python · PyQt6",
        "Псевдонимы в журналах",
        "Один логин получает общий псевдоним в текстовом логе, JSON, JSONL и CSV. В копиях "
        "можно проследить цепочку событий по этому псевдониму.",
        "Лог шлюза до и после замены имён и адресов",
        ("Правила замены", "src/logveil/core.py"),
        security=True,
    ),
    Project(
        "OnceOnly",
        "onceonly",
        "Python · FastAPI · SQLite",
        "Стенд для повторных HTTP-запросов",
        "На графике каждый столбик открывает ответ сервера. У повторного запроса есть ссылка на "
        "первое решение с тем же ключом.",
        "Время решения по двадцати запросам с одним ключом и журнал SQLite",
        ("Транзакция", "src/onceonly/store.py"),
    ),
    Project(
        "VaultTrail",
        "vaulttrail",
        "Python · SQLite · PySide6",
        "Зашифрованные резервные копии",
        "Хранит версии папки в одном файле. При восстановлении читает файлы с диска повторно "
        "и сверяет контрольные суммы до появления папки по выбранному пути.",
        "Четыре снимка каталога метеостанций и статистика занятых блоков",
        ("Восстановление", "docs/recovery.md"),
        security=True,
        windows=("v0.1.1", "VaultTrail-0.1.1-x64-portable.zip"),
    ),
)

CATEGORIES = {
    "all": "Все",
    "python": "Python",
    "demo": "Демо",
    "security": "Безопасность",
    "windows": "Windows",
}


def icon(name: str) -> str:
    return f'<svg aria-hidden="true"><use href="#{name}"/></svg>'


def link(url: str, label: str, name: str, kind: str = "") -> str:
    return (
        f'<a class="{kind}" href="{escape(url)}" tabindex="0" '
        f'aria-label="{escape(label)} · {escape(name)}">{escape(label)}</a>'
    )


def project_html(p: Project, featured: bool) -> str:
    demo = f"{PAGES}/{p.repo}/{p.demo or ''}"
    actions = []
    if p.demo is not None:
        actions.append(link(demo, "Открыть демо", p.name, "demo"))
    actions.append(link(p.source, "Код", p.name, "source"))
    more, path = p.detail
    detail = f"{PAGES}/{p.repo}/{path}" if path.startswith("#") else f"{p.source}/blob/main/{path}"
    actions.append(link(detail, more, p.name))
    download = ""
    if p.windows:
        tag, filename = p.windows
        zip_url = f"{p.source}/releases/download/{tag}/{filename}"
        archive = link(zip_url, "Windows x64 · ZIP", p.name, "package")
        release = link(f"{p.source}/releases/tag/{tag}", tag, p.name)
        download = f'<div class="downloads">{icon("download")}{archive}{release}</div>'
    elif p.release:
        actions.append(link(f"{p.source}/releases/latest", "Скачать", p.name))
    loading = 'fetchpriority="high"' if featured else 'loading="lazy"'
    target = demo if p.demo is not None else p.source
    purpose = "Демо" if p.demo is not None else "GitHub"
    return f"""
    <article class="project{" featured" if featured else ""}" data-tags="{" ".join(p.categories)}">
      <a class="screen" href="{target}" tabindex="0" aria-label="{purpose} · {escape(p.name)}">
        <img src="preview/{p.preview}.webp" alt="{escape(p.alt)}" {loading} width="640" height="400">
      </a>
      <div class="content">
        <div class="stack">{escape(p.stack)}</div>
        <h2>{escape(p.name)}</h2>
        <p class="task">{escape(p.task)}</p>
        <p class="description">{escape(p.description)}</p>
        <div class="actions">{"".join(actions)}</div>
        {download}
      </div>
    </article>"""


def render() -> str:
    tabs = []
    for tag, label in CATEGORIES.items():
        total = sum(tag in project.categories for project in PROJECTS)
        tabs.append(f'<a tabindex="0" href="#{tag}">{label}<span>{total}</span></a>')
    return Template((SITE / "index.html").read_text("utf8")).substitute(
        filters="\n".join(tabs),
        cards="\n".join(project_html(p, i == 0) for i, p in enumerate(PROJECTS)),
        github=GITHUB,
        account=ACCOUNT,
        url=f"{PAGES}/{ACCOUNT}/",
    )


def build() -> None:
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
    previews = {"header", *(p.preview for p in PROJECTS)}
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
