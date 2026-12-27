"""Проверки страницы и README без сети и сторонних библиотек."""

import re
import unittest
from html.parser import HTMLParser
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
from urllib.parse import urlsplit

import build


class Document(HTMLParser):
    def __init__(self, html: str):
        super().__init__()
        self.elements: list[tuple[str, dict[str, str | None]]] = []
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        self.elements.append((tag, dict(attrs)))

    def values(self, name):
        return [attr.get(name) for tag, attr in self.elements if attr.get(name)]


class GalleryTests(unittest.TestCase):
    def setUp(self):
        self.readme = (build.ROOT / "README.md").read_text("utf8")
        self.html = build.render()
        self.doc = Document(self.html)

    def test_every_project_has_code_and_a_preview(self):
        projects = build.PROJECTS
        names = {p.repo for p in projects}
        self.assertEqual(len(projects), len(names))
        self.assertEqual(self.html.count("<article "), len(projects))
        for p in projects:
            with self.subTest(project=p.name):
                self.assertIn(p.source, self.doc.values("href"))
                self.assertIn(f"preview/{p.preview}.webp", self.doc.values("src"))
                self.assertTrue(p.alt.strip())
                self.assertIn(p.name, self.html)

    def test_demo_and_package_links(self):
        hrefs = self.doc.values("href")
        for p in build.PROJECTS:
            if p.demo is not None:
                page = f"{build.PAGES}/{p.repo}/"
                self.assertIn(page + p.demo, hrefs)
                self.assertIn(f'aria-label="Открыть демо · {p.name}"', self.html)
            if p.windows:
                tag, name = p.windows
                self.assertTrue(name.endswith(".zip"))
                self.assertIn(f"{p.source}/releases/download/{tag}/{name}", hrefs)
                self.assertIn(f"{p.source}/releases/tag/{tag}", hrefs)

    def test_navigation_and_icons(self):
        ids = self.doc.values("id")
        self.assertEqual(len(ids), len(set(ids)))
        allowed = set(ids) | set(build.CATEGORIES)
        for url in self.doc.values("href"):
            if url.startswith("#"):
                self.assertIn(url[1:], allowed)
            if urlsplit(url).scheme:
                self.assertEqual(urlsplit(url).scheme, "https")
                self.assertIn(urlsplit(url).hostname, {"github.com", "asumovskiy.github.io"})
        tags = [s.split() for s in self.doc.values("data-tags")]
        for tag, label in build.CATEGORIES.items():
            count = sum(tag in group for group in tags)
            self.assertGreater(count, 0)
            self.assertIn(f'href="#{tag}">{label}<span>{count}</span>', self.html)

    def test_keyboard_links(self):
        # WebKit с настройками по умолчанию пропускает обычные ссылки при нажатии Tab.
        links = [attr for tag, attr in self.doc.elements if tag == "a"]
        self.assertEqual(links[0]["href"], "#catalog")
        explicit = {a["href"] for a in links if a.get("tabindex") == "0"}
        self.assertEqual(explicit, {a["href"] for a in links})

    def test_profile_links_point_to_listed_projects(self):
        links = re.findall(r"\]\((https://[^)]+)\)", self.readme)
        links.extend(Document(self.readme).values("href"))
        gallery = f"{build.PAGES}/{build.ACCOUNT}/"
        self.assertIn(gallery, links)
        sources = {p.source for p in build.PROJECTS}
        demos = {f"{build.PAGES}/{p.repo}/" for p in build.PROJECTS if p.demo is not None}
        selected = set(links) & sources
        self.assertTrue(selected)
        self.assertLess(len(selected), len(sources))
        for url in links:
            with self.subTest(url=url):
                page, _, fragment = url.partition("#")
                if page == gallery:
                    self.assertIn(fragment, {"", *build.CATEGORIES})
                elif page.startswith(build.PAGES):
                    self.assertIn(page, demos)
                else:
                    self.assertTrue(
                        any(page == repo or page.startswith(repo + "/") for repo in selected)
                    )

    def test_readme_images_and_filters(self):
        assets = re.findall(r"preview/[a-z-]+\.webp", self.readme)
        self.assertIn("preview/smena-detail.webp", assets)
        self.assertIn("preview/smena.webp", assets)
        for name in assets:
            data = (build.ROOT / name).read_bytes()
            self.assertEqual(data[8:12], b"WEBP", name)
        hashes = re.findall(re.escape(f"{build.PAGES}/{build.ACCOUNT}/#") + "([a-z]+)", self.readme)
        self.assertEqual(set(hashes), {"demo", "windows"})

    def test_published_files_are_local_and_complete(self):
        with TemporaryDirectory() as tmp, patch.object(build, "DEST", Path(tmp) / "page"):
            build.build()
            self.assertEqual((build.DEST / "index.html").read_text("utf8"), self.html)
            self.assertTrue((build.DEST / "fonts/Golos-LICENSE.txt").is_file())
            assets = self.doc.values("src")
            assets.extend(url for url in self.doc.values("href") if url.endswith((".css", ".svg")))
            css = (build.DEST / "style.css").read_text("utf8")
            assets.extend(re.findall(r"url\(['\"]?([^)'\"]+)", css))
            for name in assets:
                self.assertFalse(urlsplit(name).netloc)
                self.assertNotIn("..", Path(name).parts)
                self.assertTrue((build.DEST / name).is_file(), name)
            for path in build.DEST.rglob("*"):
                if path.is_file():
                    self.assertIn(
                        path.suffix, {".webp", ".woff2", ".txt", ".svg", ".css", ".html", ".js"}
                    )


if __name__ == "__main__":
    unittest.main()
