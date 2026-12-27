"""Offline checks on published file inventory rows and MITE identifier tables."""

import hashlib
import json
import shutil
import tempfile
import unittest
from pathlib import Path

from experiments.metadata_pilot.collection import collect, open_collection


class LinkedTableTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        self.plan = root / "plan.toml"
        self.output = root / "catalogue"
        self.current = self.output / "catalogue.json"
        experiments = Path(__file__).resolve().parents[2]
        # The archive inventory exercises the existing administrative table.
        # The three independent tables retain their published identifiers.
        self.base = f'''
[[metadata]]
file = "{experiments / 'example-data/inventory.csv'}"
source = "experiments/example-data/inventory.csv"
releases = ["r0.2", "2024-08"]
'''
        data = experiments / "linked-metadata"
        for name in ("mite_entries", "mibig_links", "link_references"):
            shutil.copyfile(data / f"{name}.csv", root / f"{name}.csv")
        self.links = root / "mibig_links.csv"
        self.entries = self.table("mite_entries", "mite_id")
        self.pairs = self.link_table()
        self.citations = self.table("link_references", "mibig_id", "mite_id", "reference_id",
                                    parent="mibig_links", via=["mibig_id", "mite_id"])
        self.full = self.entries + self.pairs + self.citations

    def table(self, name, *key, parent=None, via=None):
        path = self.plan.parent / f"{name}.csv"
        text = f'''
[[table]]
name = "{name}"
file = "{path.name}"
source = "experiments/linked-metadata/{path.name}"
sha256 = "{hashlib.sha256(path.read_bytes()).hexdigest()}"
key = {json.dumps(key)}
'''
        if parent:
            text += f'references = [{{columns = {json.dumps(via)}, table = "{parent}"}}]\n'
        return text

    def link_table(self):
        return self.table("mibig_links", "mibig_id", "mite_id", parent="mite_entries", via=["mite_id"])

    def build(self, tables):
        self.plan.write_text(self.base + tables)
        return collect(self.plan, self.output)

    def test_composite_join_and_restart(self):
        first = self.build(self.full)
        self.assertEqual(first["records"], 1268)
        self.assertEqual(first["table_rows"], {"mite_entries": 563, "mibig_links": 357, "link_references": 529})
        restart = self.build(self.full)
        self.assertEqual(restart["tables_reused"], 3)
        self.assertFalse(restart["published"])
        self.links.rename(self.links.with_suffix(".offline"))
        with open_collection(self.output) as db:
            counts = db.execute("""
                SELECT count(*), count(DISTINCT (mibig_id, mite_id)), count(DISTINCT mibig_id),
                       countif(reference_id != reference_raw)
                FROM link_references JOIN mibig_links USING (mibig_id, mite_id)
            """).fetchone()
            self.assertEqual(counts, (529, 357, 172, 3))

    def test_incomplete_pair_table_rejects_orphan_citations(self):
        self.build(self.entries)
        before = self.current.read_bytes()
        # Omit one of two links for the same MIBiG ID, so joining only
        # on that ID would incorrectly accept the affected references.
        rows = self.links.read_bytes().splitlines(keepends=True)
        self.links.write_bytes(b"".join(rows[:2] + rows[3:]))
        with self.assertRaisesRegex(ValueError, "Unmatched reference"):
            self.build(self.entries + self.link_table() + self.citations)
        self.assertEqual(before, self.current.read_bytes())

    def test_cannot_drop_or_change_a_published_table(self):
        self.build(self.full)
        before = self.current.read_bytes()
        with self.assertRaisesRegex(ValueError, "drop"):
            self.build(self.entries + self.pairs)
        self.links.write_bytes(b"".join(self.links.read_bytes().splitlines(keepends=True)[:3]))
        with self.assertRaisesRegex(ValueError, "SHA-256"):
            self.build(self.full)
        with self.assertRaisesRegex(ValueError, "redefine"):
            self.build(self.entries + self.link_table() + self.citations)
        self.assertEqual(before, self.current.read_bytes())

    def test_invalid_table_names_and_nonunique_key(self):
        for name in ("records", "part_0", "mite.entries"):
            with self.subTest(name=name), self.assertRaisesRegex(ValueError, "table name"):
                self.build(self.entries.replace('name = "mite_entries"', f'name = "{name}"'))
        with self.assertRaisesRegex(ValueError, "duplicate"):
            self.build(self.entries + self.entries)
        with self.assertRaisesRegex(ValueError, "Duplicate key"):
            self.build(self.table("mibig_links", "mibig_id"))
        self.assertFalse(self.current.exists())
