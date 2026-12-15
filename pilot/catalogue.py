"""Immutable CSV metadata snapshots and aggregate comparisons on local disk."""

import csv
import hashlib
import json
import re
import tempfile
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path

import duckdb


# Source digests in the manifests created by the retired demo. Check the
# content rather than reserving filenames that real datasets might also use.
_RETIRED_INPUTS = {
    "1a1698a6721d6e8cd44e3ef28a6bc8091300858f68505b559622f6fa4cc875ab",
    "0cb29cd782af6bd8b2ffa38a81bd45715e3f4904fe0a8372d768d3bb15ab25c8",
    "8fac34c3ee367ab42e725247e4846b13c350e9f47b0b7e6df9072c97f2da4ded",
}


def _check_source(digest: str) -> None:
    if digest in _RETIRED_INPUTS:
        raise ValueError("Retired demo data detected. Use an original metadata export.")


@contextmanager
def _session(scratch: Path | None):
    """Keep temporary CSVs and DuckDB spill files off the source disk."""
    with tempfile.TemporaryDirectory(dir=scratch, prefix="metadata-") as tmp:
        config = {"threads": 2, "memory_limit": "512MB", "temp_directory": tmp}
        with duckdb.connect(config=config) as db:
            yield db, Path(tmp)


def _copy_and_hash(source: Path, destination: Path) -> str:
    # Hash the exact bytes we copy, in one sequential pass.
    digest = hashlib.sha256()
    with source.open("rb") as src, destination.open("xb") as dest:
        while chunk := src.read(1024 * 1024):
            digest.update(chunk)
            dest.write(chunk)
    return digest.hexdigest()


def _fields(local: Path) -> list[str]:
    with local.open(encoding="utf-8-sig", newline="") as stream:
        header = next(csv.reader(stream), [])
    if len(header) < 2 or header[0] != "record_id":
        raise ValueError("Expected record_id followed by at least one metadata field")
    if len(set(header)) != len(header) or any(
        not re.fullmatch(r"[a-z][a-z0-9_]*", name) for name in header
    ):
        raise ValueError("Use unique lowercase column names with letters, digits and underscores")
    return header[1:]


def snapshot(source_csv: Path, output_directory: Path, scratch: Path | None = None) -> dict:
    """Publish a new version only after validating the written Parquet file."""
    source, output = Path(source_csv), Path(output_directory)
    if output.exists():
        raise FileExistsError(output)
    output.parent.mkdir(parents=True, exist_ok=True)
    with _session(scratch) as (db, tmp), tempfile.TemporaryDirectory(
        dir=output.parent, prefix=".pending-"
    ) as pending:
        local = tmp / "incoming.csv"
        digest = _copy_and_hash(source, local)
        _check_source(digest)
        fields = _fields(local)
        records = tmp / "records.parquet"
        # Explicit types preserve IDs such as 0001, partial dates, and literal NA.
        types = {name: "VARCHAR" for name in ["record_id", *fields]}
        incoming = db.read_csv(
            str(local), columns=types, header=True, delimiter=",", quotechar='"',
            escapechar='"', auto_detect=False, parallel=False, strict_mode=True,
        )
        incoming.write_parquet(str(records), compression="zstd")
        db.read_parquet(str(records)).create_view("saved")
        missing_sql = ", ".join(f'count(*) - count("{name}")' for name in fields)
        rows, unique_ids, invalid_ids, *missing = db.execute(f"""
            SELECT count(*), count(DISTINCT record_id),
                   count(*) FILTER (WHERE record_id IS NULL OR record_id = ''
                                    OR record_id != trim(record_id)
                                    OR regexp_matches(record_id, '^[[:space:]]|[[:space:]]$')),
                   {missing_sql}
            FROM saved
        """).fetchone()
        if not rows:
            raise ValueError("No metadata records")
        if invalid_ids:
            raise ValueError("Missing record_id or surrounding whitespace")
        if unique_ids != rows:
            raise ValueError("Duplicate record_id in this snapshot")

        manifest = {
            "version": output.name,
            "created_utc": datetime.now(timezone.utc).isoformat(),
            "source": source.name,
            "source_sha256": digest,
            "source_bytes": local.stat().st_size,
            "parquet_bytes": records.stat().st_size,
            "rows": rows,
            "missing": dict(zip(fields, missing)),
        }
        manifest["parquet_sha256"] = _copy_and_hash(records, Path(pending) / "records.parquet")
        (Path(pending) / "manifest.json").write_text(
            json.dumps(manifest, indent=2) + "\n", encoding="utf-8"
        )
        Path(pending).rename(output)
    return manifest


def compare(before_directory: Path, after_directory: Path, scratch: Path | None = None) -> dict:
    """Compare two full versions of the same collection by exact record ID."""
    with _session(scratch) as (db, tmp):
        columns = []
        for directory, alias in [(before_directory, "older"), (after_directory, "newer")]:
            root = Path(directory)
            manifest = json.loads((root / "manifest.json").read_text(encoding="utf-8"))
            _check_source(manifest["source_sha256"])
            records = tmp / f"{alias}.parquet"
            digest = _copy_and_hash(root / "records.parquet", records)
            if digest != manifest["parquet_sha256"]:
                raise ValueError(f"Parquet checksum mismatch in {root}")
            relation = db.read_parquet(str(records))
            columns.append(set(relation.columns) - {"record_id"})
            relation.create_view(alias)

        old, new = columns
        common = sorted(old & new)
        # All counts come from a single join. Whole records that appear or
        # disappear are not changes to fields on an existing record.
        shared = "a.record_id IS NOT NULL AND b.record_id IS NOT NULL"
        predicates = ["a.record_id IS NULL", "b.record_id IS NULL", shared]
        for field in common:
            quoted = '"' + field.replace('"', '""') + '"'
            predicates.extend([
                f"a.{quoted} <> b.{quoted}",
                f"a.record_id IS NOT NULL AND a.{quoted} IS NULL AND b.{quoted} IS NOT NULL",
                f"b.record_id IS NOT NULL AND a.{quoted} IS NOT NULL AND b.{quoted} IS NULL",
            ])
        counts = ", ".join(f"count(*) FILTER (WHERE {p})" for p in predicates)
        added, removed, overlap, *values = db.execute(f"""
            SELECT {counts}
            FROM older a FULL OUTER JOIN newer b ON a.record_id = b.record_id
        """).fetchone()
        return {
            "added": added, "removed": removed, "shared": overlap,
            "new_fields": sorted(new - old),
            "dropped_fields": sorted(old - new),
            "fields": {
                field: dict(zip(("changed", "filled", "lost"), values[3 * i:3 * i + 3]))
                for i, field in enumerate(common)
            },
        }
