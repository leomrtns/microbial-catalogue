import csv
import hashlib
import json
import tempfile
import unittest
from pathlib import Path

import duckdb

from experiments.metadata_pilot.catalogue import compare, snapshot


class MetadataPilotTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(prefix="test-only-snapshot-")
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.source = self.root / "published records.csv"
        self.dates = Path(__file__).resolve().parents[2] / "example-data" / "dated_records.csv"
        with self.dates.open(newline="") as stream:
            self.rows = {r["record_id"]: r for r in csv.DictReader(stream)}

    def export(self, ids, fields, omit=(), years_only=False):
        """Project real rows with different field coverage and date precision."""
        with self.source.open("w", newline="") as stream:
            writer = csv.DictWriter(stream, ["record_id", *fields], extrasaction="ignore")
            writer.writeheader()
            for key in ids:
                row = self.rows[key].copy()
                if key in omit:
                    row.pop("country")
                if years_only and len(row["collection_date"]) == 10:
                    row["collection_date"] = row["collection_date"][:4]
                writer.writerow(row)

    def test_published_counts_and_archive_inventory_survive_import(self):
        data = Path(__file__).resolve().parents[2] / "example-data"
        with duckdb.connect() as db:
            for name in ("study_counts", "inventory"):
                destination = self.root / name
                snapshot(data / f"{name}.csv", destination)
                db.read_parquet(str(destination / "records.parquet")).create_view(name)
            counts = db.execute("""
                SELECT count(*), sum(unknown::BIGINT), sum(research::BIGINT),
                       sum(surveillance::BIGINT) FROM study_counts
            """).fetchone()
            groups = db.execute("SELECT project_group, count(*) FROM inventory GROUP BY 1")
            self.assertEqual(counts, (20, 517503, 589437, 974978))
            self.assertEqual(dict(groups.fetchall()), {"named": 580, "mixed": 251, "unknown": 437})

    def test_previous_demo_snapshot_rejected_even_if_renamed(self):
        # A real digest from the old manifest is sufficient. No old rows are needed.
        legacy = self.root / "renamed"
        legacy.mkdir()
        old_digest = "0cb29cd782af6bd8b2ffa38a81bd45715e3f4904fe0a8372d768d3bb15ab25c8"
        (legacy / "manifest.json").write_text(json.dumps({"source_sha256": old_digest}))
        with self.assertRaisesRegex(ValueError, "Retired demo"):
            compare(legacy, legacy)

    def test_revision_keeps_original_values_and_counts_only_shared_edits(self):
        before, after = self.root / "before", self.root / "after"
        fields = ["country", "collection_date", "hq_filter"]
        shared = ["0012", "0013", "0020", "0071"]
        self.export(shared + ["0018"], fields, omit=["0012"])
        digest = hashlib.sha256(self.source.read_bytes()).hexdigest()
        manifest = snapshot(self.source, before)
        self.assertEqual(manifest["rows"], 5)
        self.assertEqual(manifest["missing"]["country"], 2)
        self.assertEqual(manifest["missing"]["collection_date"], 1)

        self.export(shared + ["0525"], fields, omit=["0013"], years_only=True)
        snapshot(self.source, after)
        result = compare(before, after)
        self.assertEqual((result["shared"], result["added"], result["removed"]), (4, 1, 1))
        self.assertEqual(result["fields"]["country"], {"changed": 0, "filled": 1, "lost": 1})
        self.assertEqual(result["fields"]["collection_date"], {"changed": 1, "filled": 0, "lost": 0})

        saved = json.loads((before / "manifest.json").read_text())
        self.assertEqual(saved["source_sha256"], digest)
        with duckdb.connect() as db:
            rows = db.execute(
                "SELECT record_id, hq_filter, collection_date FROM read_parquet(?) "
                "WHERE record_id IN ('0020', '0071') ORDER BY record_id",
                [str(before / "records.parquet")],
            ).fetchall()
        self.assertEqual(rows, [("0020", "CHECKM2_MAX_CONTAM,MAX_CONTIG_NUM", None),
                                ("0071", "PASS", "2016-01-13")])

    def test_invalid_ids_do_not_publish_a_snapshot(self):
        header, row, *_ = self.dates.read_text().splitlines()
        # Remove a key, pad it or repeat its actual source row.
        for name, body in [("empty", row[4:]), ("whitespace", "\t" + row), ("duplicate", row + "\n" + row)]:
            with self.subTest(name=name):
                self.source.write_text(f"{header}\n{body}\n")
                target = self.root / name
                with self.assertRaises(ValueError):
                    snapshot(self.source, target)
                self.assertFalse(target.exists())

    def test_schema_changes_are_separate_from_lost_values(self):
        old, new = self.root / "old", self.root / "new"
        self.export(["0001"], ["collection_date", "country"])
        snapshot(self.source, old)
        self.export(["0001"], ["country", "hq_filter"])
        result = snapshot(self.source, new)
        self.assertEqual(result["missing"]["hq_filter"], 0)
        report = compare(old, new)
        self.assertEqual(report["new_fields"], ["hq_filter"])
        self.assertEqual(report["dropped_fields"], ["collection_date"])
        self.assertEqual(set(report["fields"]), {"country"})

    def test_modified_snapshot_is_rejected_before_comparison(self):
        version = self.root / "archive"
        self.export(["0001"], ["collection_date"])
        snapshot(self.source, version)
        with (version / "records.parquet").open("ab") as f:
            f.write(b"damage")
        with self.assertRaisesRegex(ValueError, "checksum"):
            compare(version, version)

    def test_existing_version_cannot_be_overwritten(self):
        target = self.root / "original"
        self.export(["0012"], ["country"])
        snapshot(self.source, target)
        files = [target / "manifest.json", target / "records.parquet"]
        original = [path.read_bytes() for path in files]
        self.export(["0013"], ["country"])
        with self.assertRaises(FileExistsError):
            snapshot(self.source, target)
        self.assertEqual([path.read_bytes() for path in files], original)
