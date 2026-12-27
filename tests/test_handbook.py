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
        self.assertTrue(links)
        self.assertEqual(links, [(title, re.search(r"\]\((.+?)\)", group)[1]) for title, group in parts])
