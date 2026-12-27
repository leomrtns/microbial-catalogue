"""Keep the handbook's navigation in sync with its published headings."""

import re
import unittest
from pathlib import Path

DOCS = Path(__file__).resolve().parents[1] / "docs"


class HandbookTests(unittest.TestCase):
    def test_sidebar_titles(self):
        sidebar = (DOCS / "_sidebar.md").read_text(encoding="utf-8")
        entries = re.findall(r"\[([0-9]+|[A-Z])\. (.+?)\]\(([^)]+\.md)\)", sidebar)
        pages = {p.name for p in DOCS.glob("*.md")} - {"README.md", "_sidebar.md"}
        self.assertCountEqual([path for _, _, path in entries], pages)
        chapter_count = sum(number.isdecimal() for number, _, _ in entries)
        numbers = [str(i + 1) for i in range(chapter_count)]
        numbers.extend(chr(ord("A") + i) for i in range(len(entries) - chapter_count))
        self.assertEqual([number for number, _, _ in entries], numbers)
        for number, title, path in entries:
            with self.subTest(number=number, path=path):
                heading = (DOCS / path).read_text(encoding="utf-8").splitlines()[0]
                self.assertEqual(heading, "# " + title)

    def test_readme_navigation_titles(self):
        readme = (DOCS.parent / "README.md").read_text(encoding="utf-8")
        for line in readme.splitlines():
            if " · " not in line:
                continue
            for title, path in re.findall(r"\[([^]]+)\]\(docs/([^)]+\.md)\)", line):
                with self.subTest(path=path):
                    heading = (DOCS / path).read_text(encoding="utf-8").splitlines()[0]
                    self.assertEqual(heading, "# " + title)

    def test_part_titles_and_destinations(self):
        cover = (DOCS / "README.md").read_text(encoding="utf-8")
        sidebar = (DOCS / "_sidebar.md").read_text(encoding="utf-8")
        links = re.findall(r"^\d+\. \[(.+?)\]\((.+?)\)$", cover, re.MULTILINE)
        parts = re.findall(r"^- [IV]+\. (.+)\n((?:  .+\n)+)", sidebar, re.MULTILINE)
        self.assertEqual(len(links), 4)
        self.assertEqual(links[-1][1], "quickstart.md")
        self.assertNotIn("Title page", sidebar)
        self.assertEqual(links, [(title, re.search(r"\]\((.+?)\)", group)[1]) for title, group in parts])

    def test_textbook_is_independent_of_the_pilot(self):
        sidebar = (DOCS / "_sidebar.md").read_text(encoding="utf-8")
        textbook, project = sidebar.split("- IV. ")
        chapters = re.compile(r"\]\(([^)]+\.md)\)")
        project_pages = set(chapters.findall(project))
        for name in chapters.findall(textbook):
            with self.subTest(chapter=name):
                text = (DOCS / name).read_text(encoding="utf-8").split("## References")[0]
                self.assertNotRegex(text, r"(?i)\b(?:metadata[_ ]pilot|pilot|part IV)\b|\bexperiments/")
                links = re.findall(r"\]\(([^)#]+\.md)(?:#[^)]*)?\)", text)
                self.assertFalse(project_pages.intersection(links))

    def test_repository_links(self):
        root = DOCS.parent
        pages = [*root.glob("*.md"), *DOCS.glob("*.md"), *(root / "experiments").rglob("*.md")]
        github = re.compile(r"https://github.com/leomrtns/microbial-catalogue/(?:tree|blob)/main/(.*)")
        for page in pages:
            text = page.read_text(encoding="utf-8")
            for href in re.findall(r"\]\(([^)]+)\)", text):
                path = href.partition("#")[0]
                if match := github.fullmatch(path):
                    target = root / match[1]
                elif not path or "://" in path:
                    continue
                else:
                    target = page.parent / path
                with self.subTest(page=page.name, link=href):
                    self.assertTrue(target.exists(), f"Missing {target}")
