"""Test transport errors and field formatting in temporary directories only.

These edge cases cannot verify the schema or contents of any live release.
"""

import csv
import hashlib
import io
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from urllib.error import HTTPError

import duckdb

from experiments.metadata_pilot import download_metadata as metadata


class Response(io.BytesIO):
    status = 200

    def __init__(self, content, length=None):
        super().__init__(content)
        self.headers = {"Content-Length": str(length if length is not None else len(content))}


class MetadataDownloads(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="test-only-download-")
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name) / "output"
        self.enterContext(patch.object(metadata, "SOURCES", {
            tag: (f"test-only-{tag}.parquet", tag) for tag in ("a", "b", "c")
        }))
        self.keys = list(metadata.SOURCES)
        self.name = metadata.SOURCES[self.keys[0]][0]
        self.http = self.enterContext(
            patch("experiments.metadata_pilot.download_metadata.urllib.request.build_opener")
        ).return_value.open
        path = Path(tmp.name) / "test-only.parquet"
        # Exercise transfer and the preview projection with published fields.
        # The ordinal stands in for the private key only in this transport test.
        source = Path(__file__).resolve().parents[2] / "example-data" / "dated_records.csv"
        with duckdb.connect() as db:
            db.execute("""
                COPY (
                    SELECT record_id AS run_accession, hq_filter, country, collection_date
                    FROM read_csv($source, all_varchar = true)
                ) TO $dest (FORMAT PARQUET)
            """, {"source": str(source), "dest": str(path)})
        self.content = path.read_bytes()

    def test_download_summary_and_offline_preview(self):
        self.http.return_value = Response(self.content)
        metadata.collect(self.folder, self.keys[:1])
        self.assertEqual((self.folder / self.name).read_bytes(), self.content)
        report = (self.folder / metadata.REPORT).read_text()
        self.assertNotIn("Netherlands", report)
        self.assertFalse((self.folder / metadata.PREVIEW).exists())
        info = json.loads(report)["files"][self.name]
        self.assertEqual(info["sha256"], hashlib.sha256(self.content).hexdigest())
        self.assertEqual(info["rows"], 2004)
        self.assertEqual(info["country_and_date"], 258)
        self.assertEqual(info["date_formats"], dict(year=200, month=2, day=27, other=29))
        self.assertIsNone(info["nonblank"]["host"])
        metadata.collect(self.folder, self.keys[:1], offline=True, preview=True)
        self.http.assert_called_once()
        with (self.folder / metadata.PREVIEW).open(newline="") as stream:
            rows = list(csv.DictReader(stream))
        self.assertEqual(len(rows), 50)
        self.assertEqual(rows[0]["country"], "Netherlands")
        self.assertEqual(rows[0]["collection_date"], "2006/2012")
        self.assertEqual(rows[1]["collection_date"], "")
        self.assertNotIn("run_accession", rows[0])
        self.assertNotIn("hq_filter", rows[0])
        self.assertNotIn("CHECKM2_MAX_CONTAM", str(rows))

    def test_denial_stops_and_restart_reuses_completed_files(self):
        denied = HTTPError("https://example.invalid/", 403, "Forbidden", {}, None)
        self.http.side_effect = [Response(self.content), denied]
        with self.assertRaises(HTTPError):
            metadata.collect(self.folder, self.keys)
        self.assertEqual(self.http.call_count, 2)
        self.assertEqual(list(self.folder.iterdir()), [self.folder / self.name])
        self.http.side_effect = [Response(self.content), Response(self.content)]
        result = metadata.collect(self.folder, self.keys, preview=True)
        self.assertEqual(len(result["files"]), 3)
        self.assertEqual(self.http.call_count, 4)

    def test_invalid_transfers_are_not_published(self):
        for payload in (Response(b"<html>login</html>"), Response(self.content, len(self.content) + 1),
                        Response(self.content[:-10])):
            self.http.return_value = payload
            with self.assertRaises((ValueError, duckdb.Error)):
                metadata.collect(self.folder, self.keys[:1])
            self.assertEqual(list(self.folder.iterdir()), [])

    def test_offline_missing_file_and_changed_copy(self):
        with self.assertRaises(FileNotFoundError):
            metadata.collect(self.folder, self.keys, offline=True)
        source = self.folder / self.name
        source.write_bytes(self.content)
        metadata.collect(self.folder, self.keys[:1], offline=True)
        source.write_bytes(self.content + b"corrupted")
        with self.assertRaisesRegex(ValueError, "differs"):
            metadata.collect(self.folder, self.keys[:1])
        self.http.assert_not_called()
