import hashlib
import json
import tempfile
import unittest
from pathlib import Path

import duckdb

from pilot.catalogue import compare, snapshot


class MetadataPilotTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.source = self.root / "office records.csv"

    def test_revision_keeps_original_values_and_counts_only_shared_edits(self):
        before, after = self.root / "before", self.root / "after"
        self.source.write_text(
            'record_id,office,code\n001,"London, UK",007\n1,,008\n'
            '2,Paris,\n3,Oslo,009\nold,Rome,011\n'
        )
        digest = hashlib.sha256(self.source.read_bytes()).hexdigest()
        manifest = snapshot(self.source, before)
        self.assertEqual(manifest["rows"], 5)
        self.assertEqual(manifest["missing"]["office"], 1)
        self.assertEqual(manifest["missing"]["code"], 1)

        self.source.write_text(
            'record_id,office,code\n1,Lisbon,008\n001,"London, UK",7\n'
            '3,,009\n2,Paris,010\nnew,,\n'
        )
        snapshot(self.source, after)
        result = compare(before, after)
        self.assertEqual((result["shared"], result["added"], result["removed"]), (4, 1, 1))
        self.assertEqual(result["fields"]["office"], {"changed": 0, "filled": 1, "lost": 1})
        self.assertEqual(result["fields"]["code"], {"changed": 1, "filled": 1, "lost": 0})

        saved = json.loads((before / "manifest.json").read_text())
        self.assertEqual(saved["source_sha256"], digest)
        with duckdb.connect() as db:
            rows = db.execute(
                "SELECT record_id, office, code FROM read_parquet(?) "
                "WHERE record_id IN ('001', '1') ORDER BY record_id",
                [str(before / "records.parquet")],
            ).fetchall()
        self.assertEqual(rows, [("001", "London, UK", "007"), ("1", None, "008")])

    def test_invalid_ids_do_not_publish_a_snapshot(self):
        for name, rows in [
            ("empty", ",Paris"), ("whitespace", "\t,Paris"), ("duplicate", "01,Paris\n01,Rome"),
        ]:
            with self.subTest(name=name):
                self.source.write_text(f"record_id,office\n{rows}\n")
                target = self.root / name
                with self.assertRaises(ValueError):
                    snapshot(self.source, target)
                self.assertFalse(target.exists())

    def test_schema_changes_are_separate_from_lost_values(self):
        old, new = self.root / "old", self.root / "new"
        self.source.write_text("record_id,year,city\n1,2024,Paris\n")
        snapshot(self.source, old)
        self.source.write_text("record_id,city,notes\n1,Paris,NA\n")
        result = snapshot(self.source, new)
        self.assertEqual(result["missing"]["notes"], 0)
        report = compare(old, new)
        self.assertEqual(report["new_fields"], ["notes"])
        self.assertEqual(report["dropped_fields"], ["year"])
        self.assertEqual(set(report["fields"]), {"city"})

    def test_modified_snapshot_is_rejected_before_comparison(self):
        version = self.root / "archive"
        self.source.write_text("record_id,year\n1,2024\n")
        snapshot(self.source, version)
        with (version / "records.parquet").open("ab") as f:
            f.write(b"damage")
        with self.assertRaisesRegex(ValueError, "checksum"):
            compare(version, version)

    def test_existing_version_cannot_be_overwritten(self):
        target = self.root / "original"
        self.source.write_text("record_id,office\n01,Oslo\n")
        snapshot(self.source, target)
        files = [target / "manifest.json", target / "records.parquet"]
        original = [path.read_bytes() for path in files]
        self.source.write_text("record_id,office\n01,Paris\n")
        with self.assertRaises(FileExistsError):
            snapshot(self.source, target)
        self.assertEqual([path.read_bytes() for path in files], original)
