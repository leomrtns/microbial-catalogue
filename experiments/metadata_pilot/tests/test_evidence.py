"""Check identifier contracts and missingness with published administrative fields."""

import hashlib
import unittest
from pathlib import Path

import duckdb

from experiments.metadata_pilot.tables import check_references, check_tables, region_counts


class EvidenceTests(unittest.TestCase):
    def setUp(self):
        self.file = Path(__file__).resolve().parents[2] / "example-data" / "dated_records.csv"

    def test_key_contracts(self):
        # Only the plan is inspected here. No biological records are created.
        names = ["region_status", "regions", "occurrences", "region_loci", "cluster_products"]
        tables = [{"name": name, "source": self.file.name, "file": str(self.file),
                   "sha256": hashlib.sha256(self.file.read_bytes()).hexdigest()} for name in names]
        with self.assertRaisesRegex(ValueError, "row count"):
            check_tables(tables)
        tables[1]["rows"] = 0
        check_tables(tables)
        self.assertEqual(tables[3]["references"], [
            {"columns": ["record_id", "region_id"], "table": "regions"},
            {"columns": ["record_id", "locus_id"], "table": "occurrences"},
        ])
        self.assertEqual(tables[4]["key"], ["mibig_id", "product_id", "reference_id"])
        with self.assertRaisesRegex(ValueError, "Invalid reference"):
            check_tables(tables[1:])

    def test_missing_status_and_observed_zero(self):
        # Exercise the counting rule in memory using quality flags and reported
        # dates. No GECCO result is inferred or persisted. Omit the last status
        # so a missing status is exercised separately from a failed check.
        with duckdb.connect() as db:
            db.read_csv(str(self.file), all_varchar=True).create_view("records")
            db.execute("""
                CREATE VIEW region_status AS
                SELECT record_id, hq_filter AS status FROM records WHERE record_id < '2004'
            """)
            db.execute("""
                CREATE VIEW regions AS
                SELECT record_id FROM records JOIN region_status USING (record_id)
                WHERE status = 'PASS' AND collection_date IS NOT NULL
            """)
            region_counts(db)
            self.assertEqual(db.execute("""
                SELECT count(*), countif(status IS NULL AND predicted_regions IS NULL),
                       countif(status <> 'PASS' AND predicted_regions IS NOT NULL),
                       countif(status = 'PASS' AND predicted_regions IS NULL)
                FROM region_counts
            """).fetchone(), (2004, 1, 0, 0))
            self.assertEqual(db.execute("""
                SELECT predicted_regions FROM region_counts
                WHERE record_id IN ('0001', '0002', '1127') ORDER BY record_id
            """).fetchall(), [(1,), (0,), (None,)])
            # Including all dated records also admits rows that failed QC.
            db.execute("CREATE OR REPLACE VIEW regions AS SELECT record_id FROM records WHERE collection_date IS NOT NULL")
            with self.assertRaisesRegex(ValueError, "without successful processing"):
                check_references(db, [{"name": "regions", "key": ["record_id"]}])
