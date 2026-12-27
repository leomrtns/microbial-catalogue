"""Reproduce the open parts of the published study offline."""

import json
import tempfile
import unittest
from pathlib import Path

import duckdb

from experiments.metadata_pilot.collection import collect
from experiments.metadata_pilot.expanded import PLAN, QUERIES, _audit, _ensure
from experiments.metadata_pilot.tables import sha256


class PublishedResultsTests(unittest.TestCase):
    def setUp(self):
        self.results = PLAN.parent / "linked-metadata"
        self.manifest = json.loads((self.results / "outputs.json").read_text())

    def test_manifest_and_reuse(self):
        self.assertEqual(self.manifest["plan_sha256"], sha256(PLAN))
        for name, record in self.manifest["files"].items():
            path = self.results / name
            self.assertEqual(record, {"bytes": path.stat().st_size, "sha256": sha256(path)})
        saved = json.loads((self.results / "audit.json").read_text())
        for name, item in self.manifest["partitions"].items():
            self.assertEqual(saved[name], {"rows": item["rows"], "mismatches": 0})
        self.assertEqual(self.manifest["partitions"]["gtdb_r232"]["parquet_sha256"],
                         self.manifest["files"]["gtdb_r232.parquet"]["sha256"])
        restart = json.loads((self.results / "restart.json").read_text())
        self.assertFalse(restart["published"])
        self.assertEqual((restart["parts_reused"], restart["tables_reused"]), (1, 5))

    def test_published_summaries_from_open_tables(self):
        with tempfile.TemporaryDirectory() as tmp, duckdb.connect(config={"threads": 2}) as db:
            db.read_parquet(str(self.results / "gtdb_r232.parquet")).create_view("gtdb_r232")
            for name in ("mite_entries", "mibig_links", "link_references"):
                path = self.results / f"{name}.csv"
                db.read_csv(str(path), all_varchar=True).create_view(name)
                item = dict(self.manifest["partitions"][name], file=str(path))
                self.assertEqual(_audit(db, item, name)["rows"], item["rows"])
            for name in ("gtdb_coverage", "mite_coverage"):
                query = (QUERIES / f"{name}.sql").read_text()
                dest = Path(tmp) / f"{name}.csv"
                db.sql(query).write_csv(str(dest), header=True)
                self.assertEqual(dest.read_bytes(), (self.results / dest.name).read_bytes())

    def test_existing_file_is_never_replaced(self):
        # An existing file with the wrong digest must stop even an online run.
        existing = self.results / "mite_entries.csv"
        source = self.manifest["partitions"]["mibig_links"]
        digest = sha256(existing)
        with self.assertRaisesRegex(ValueError, "SHA-256"):
            _ensure(existing, source["source"], source["sha256"], True)
        self.assertEqual(sha256(existing), digest)

    def test_fixed_study_preserves_a_different_collection(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = PLAN.parent / "example-data/inventory.csv"
            plan = root / "local.toml"
            plan.write_text(f'''[[metadata]]
file = "{source}"
source = "ATB file inventory"
releases = ["r0.2", "2024-08"]
''')
            collect(plan, root)
            before = (root / "catalogue.json").read_bytes()
            with self.assertRaisesRegex(ValueError, "metadata differ"):
                collect(PLAN, root, keep_metadata=True)
            self.assertEqual((root / "catalogue.json").read_bytes(), before)
