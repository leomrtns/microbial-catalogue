"""Offline bookkeeping checks with excerpts from the published file inventory."""

import csv
import gzip
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from experiments.metadata_pilot.collection import collect, open_collection


class CollectionTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.output = self.root / "catalogue"
        self.current = self.output / "catalogue.json"
        self.plan = self.root / "plan.toml"
        # These partitions exercise release bookkeeping only. The inventory
        # rows describe real archive files, not samples from these releases.
        self.inventory = Path(__file__).resolve().parents[2] / "example-data" / "inventory.csv"
        header, *rows = self.inventory.read_text().splitlines()
        for name, subset in (("a", rows[:2]), ("b", rows[2:4]), ("c", rows[4:5])):
            (self.root / f"{name}.csv").write_text("\n".join([header, *subset]) + "\n")
        self.base = self.part("a.csv", "r0.2") + self.part("b.csv", "2024-08")
        self.later = self.part("c.csv", "2025-05")
        self.plan.write_text(self.base)

    @staticmethod
    def part(file, *releases):
        return f'''
[[metadata]]
file = "{file}"
source = "experiments/example-data/inventory.csv"
releases = {json.dumps(releases)}
'''

    def run_plan(self, **kwargs):
        return collect(self.plan, self.output, **kwargs)

    def test_restart_and_append(self):
        first = self.run_plan()
        self.assertEqual(first["parts_built"], 2)
        before = self.current.stat().st_mtime_ns
        with patch("experiments.metadata_pilot.collection.snapshot", side_effect=AssertionError("rebuilt a partition")):
            self.assertFalse(self.run_plan()["published"])
        self.assertEqual(before, self.current.stat().st_mtime_ns)
        self.plan.write_text(self.base + self.later)
        result = self.run_plan()
        self.assertEqual((result["parts_built"], result["parts_reused"]), (1, 2))
        with open_collection(self.output) as db:
            counts = db.execute("SELECT source_batch, count(*) FROM records GROUP BY 1")
            self.assertEqual(dict(counts.fetchall()), {"r0.2": 2, "2024-08": 2, "2025-05": 1})
        self.plan.write_text(self.base)
        with self.assertRaisesRegex(ValueError, "drop"):
            self.run_plan()

    def test_partial_run_reuses_finished_part(self):
        self.plan.write_text(self.base.replace("b.csv", "missing.csv"))
        with self.assertRaises(FileNotFoundError):
            self.run_plan()
        self.assertFalse(self.current.exists())
        self.plan.write_text(self.base)
        self.assertEqual(self.run_plan()["parts_reused"], 1)

    def test_combined_tsv_and_release_validation(self):
        # Change only the container and column name, preserving inventory values.
        with self.inventory.open() as src, gzip.open(self.root / "all.tsv.gz", "wt") as dest:
            reader = csv.reader(src)
            writer = csv.writer(dest, delimiter="\t")
            writer.writerow(["genome", *next(reader)[1:]])
            writer.writerows(reader)
        combined = self.part("all.tsv.gz", "r0.2", "2024-08")
        for invalid in (combined + self.part("b.csv", "2024-08"), self.later, self.part("a.csv", "r0.2")):
            self.plan.write_text(invalid)
            with self.assertRaisesRegex(ValueError, "exactly once"):
                self.run_plan()
        self.plan.write_text(combined)
        self.assertEqual(self.run_plan()["records"], 1268)
        with open_collection(self.output) as db:
            self.assertEqual(db.execute("SELECT DISTINCT source_batch FROM records").fetchall(),
                             [("r0.2+2024-08",)])

    def test_overlap_does_not_replace_publication(self):
        self.run_plan()
        old = self.current.read_bytes()
        self.plan.write_text(self.base + self.later.replace("c.csv", "b.csv"))
        with self.assertRaisesRegex(ValueError, "Overlapping"):
            self.run_plan()
        self.assertEqual(old, self.current.read_bytes())
        with open_collection(self.output) as db:
            self.assertEqual(db.execute("SELECT count(*) FROM records").fetchone(), (4,))

    def test_replacement_preserves_ids_and_only_rebuilds_changed_part(self):
        self.run_plan()
        old = self.current.read_bytes()
        source = self.root / "b.csv"
        header, first, second = source.read_text().splitlines()
        source.write_text(f"{header}\n{first}\n")
        with self.assertRaisesRegex(ValueError, "remove previously"):
            self.run_plan()
        self.assertEqual(self.current.read_bytes(), old)
        # A harmless reorder changes the digest but keeps both records.
        source.write_text(f"{header}\n{second}\n{first}\n")
        result = self.run_plan()
        self.assertEqual((result["parts_built"], result["parts_reused"]), (1, 1))

    def test_input_files_are_not_needed_for_study_views(self):
        self.run_plan()
        for name in ("a.csv", "b.csv"):
            (self.root / name).rename(self.root / f"{name}.offline")
        with open_collection(self.output) as db:
            self.assertEqual(db.execute("SELECT count(*) FROM records").fetchone(), (4,))

    def test_registered_bytes_and_audit(self):
        # Test the opaque file interface using the inventory itself. No
        # PanMAN, genome or simulated biological data is created here.
        blob = self.root / "inventory.csv"
        blob.write_bytes(self.inventory.read_bytes())
        self.run_plan()
        self.plan.write_text(self.base + """
[[panman]]
label = "file-interface-test"
source = "experiments/example-data/inventory.csv"
file = "inventory.csv"
releases = ["r0.2"]
""")
        result = self.run_plan()
        self.assertEqual((result["parts_built"], result["archives_hashed"]), (0, 1))
        self.assertEqual(self.run_plan()["archives_reused"], 1)
        self.assertEqual(self.run_plan(verify=True)["archives_hashed"], 1)
        with open_collection(self.output) as db:
            self.assertEqual(db.execute("SELECT bytes FROM panman").fetchone()[0], blob.stat().st_size)
        old = self.current.read_bytes()
        blob.write_bytes(blob.read_bytes()[:-1])
        with self.assertRaisesRegex(ValueError, "bytes changed"):
            self.run_plan(verify=True)
        self.assertEqual(old, self.current.read_bytes())

    def test_bad_checksums_and_damaged_cache(self):
        self.plan.write_text(self.base + 'sha256 = "incorrect"\n')
        with self.assertRaisesRegex(ValueError, "SHA-256"):
            self.run_plan()
        self.plan.write_text(self.base)
        self.run_plan()
        parquet = next(self.output.glob("parts/*/records.parquet"))
        parquet.write_bytes(parquet.read_bytes()[:-1])
        with self.assertRaisesRegex(ValueError, "checksum mismatch"):
            self.run_plan()
