"""Supplementary metadata relations with explicit keys and source digests."""

import csv
import gzip
import hashlib
import json
import re
import tempfile
from pathlib import Path

from .catalogue import _check_source, _copy_and_hash, _session

# Plan names become quoted SQL identifiers. No arbitrary SQL is accepted.
_NAME = re.compile(r"[a-z][a-z0-9_]*")
_FIELDS = {"name", "source", "file", "sha256", "key", "columns", "references", "rows"}

# These optional tables describe identifiers supplied by the source. Including
# the assembly in both foreign keys prevents joins between unrelated contigs.
_REGION = ["record_id", "region_id"]
_LOCUS = ["record_id", "locus_id"]
_CONTRACTS = {
    "region_status": (["record_id"], [(["record_id"], "records")]),
    "regions": (_REGION, [(["record_id"], "region_status")]),
    "occurrences": (_LOCUS, [(["record_id"], "records")]),
    "region_loci": (["record_id", "region_id", "locus_id"], [(_REGION, "regions"), (_LOCUS, "occurrences")]),
    "cluster_products": (["mibig_id", "product_id", "reference_id"], []),
}


def _names(values):
    return (isinstance(values, list) and bool(values)
            and all(isinstance(v, str) and _NAME.fullmatch(v) for v in values)
            and len(values) == len(set(values)))


def check_tables(items):
    """Each reference addresses a complete key in the parent's declared order."""
    if not isinstance(items, list):
        raise ValueError("Expected [[table]] entries")
    keys = {"records": ["record_id"]}
    for table in items:
        if not isinstance(table, dict) or table.keys() - _FIELDS:
            raise ValueError("Unexpected field in table plan")
        for field in ("name", "file", "source", "sha256"):
            if not isinstance(table.get(field), str) or not table[field].strip():
                raise ValueError(f"Missing table {field}")
        name = table["name"]
        if (not _NAME.fullmatch(name) or name in keys or name in ("panman", "region_counts")
                or name.startswith("part_")):
            raise ValueError(f"Invalid, duplicate or reserved table name: {name}")
        if name in _CONTRACTS:
            key, parents = _CONTRACTS[name]
            refs = [{"columns": cols, "table": parent} for cols, parent in parents]
            if table.setdefault("key", key) != key or table.setdefault("references", refs) != refs:
                raise ValueError(f"Cannot override the keys of {name}")
            if name == "regions" and "rows" not in table:
                raise ValueError("Declare the row count of the complete region export")
        if not re.fullmatch("[0-9a-f]{64}", table["sha256"]):
            raise ValueError(f"Expected lowercase SHA-256 for {name}")
        if not _names(table.get("key")) or ("columns" in table and not _names(table["columns"])):
            raise ValueError(f"Invalid key or headerless column names for {name}")
        if "rows" in table and (type(table["rows"]) is not int or table["rows"] < 0):
            raise ValueError(f"Invalid expected row count for {name}")
        keys[name] = table["key"]
    for table in items:
        refs = table.get("references", [])
        if not isinstance(refs, list):
            raise ValueError("Expected a list of references")
        for ref in refs:
            if (not isinstance(ref, dict) or ref.keys() != {"columns", "table"}
                    or not _names(ref["columns"]) or not isinstance(ref["table"], str)
                    or ref["table"] not in keys or len(ref["columns"]) != len(keys[ref["table"]])):
                raise ValueError(f"Invalid reference from {table['name']}")


def _check_keys(db, item, columns):
    """Reject ambiguous keys before publication. Keep non-key text verbatim."""
    name, key = item["name"], item["key"]
    required = set(key)
    if name == "region_status":
        required.add("status")
    for ref in item.get("references", []):
        required.update(ref["columns"])
    if required.difference(columns):
        raise ValueError(f"Missing key or reference columns in {name}")
    invalid = " OR ".join(
        f'''"{col}" IS NULL OR "{col}" = '' OR
            regexp_matches("{col}", '^[[:space:]]|[[:space:]]$')''' for col in sorted(required)
    )
    fields = ", ".join(f'"{col}"' for col in key)
    count, bad = db.execute(f"SELECT count(*), countif({invalid}) FROM saved").fetchone()
    if count != item.get("rows", count) or (not count and "rows" not in item):
        raise ValueError(f"Unexpected row count for {name}: {count}")
    if bad:
        raise ValueError(f"Missing key or surrounding whitespace in {name}")
    if db.execute(f"SELECT 1 FROM saved GROUP BY {fields} HAVING count(*) > 1 LIMIT 1").fetchone():
        raise ValueError(f"Duplicate key in {name}")
    return count


def _convert(local, output, item, scratch):
    """Read every column as text. Explicit columns denote a headerless file."""
    delimiter = "\t" if ".tsv" in local.suffixes else ","
    has_header = "columns" not in item
    if has_header:
        opener = gzip.open if local.suffix == ".gz" else open
        with opener(local, "rt", encoding="utf-8-sig", newline="") as src:
            columns = next(csv.reader(src, delimiter=delimiter, strict=True), [])
        if not _names(columns):
            raise ValueError(f"Invalid header for {item['name']}")
    else:
        columns = item["columns"]
    with _session(scratch) as (db, _):
        table = db.read_csv(
            str(local), columns={col: "VARCHAR" for col in columns}, delimiter=delimiter,
            header=has_header, auto_detect=False, quotechar='"', escapechar='"',
            parallel=False, strict_mode=True,
        )
        table.write_parquet(str(output), compression="zstd")
        db.read_parquet(str(output)).create_view("saved")
        return _check_keys(db, item, columns)


def sha256(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def import_table(item, parent, root, scratch):
    """Cache the interpretation as well as the bytes, including column order."""
    path = (parent / item["file"]).resolve(strict=True)
    suffix = next((s for s in (".csv", ".tsv", ".csv.gz", ".tsv.gz") if path.name.endswith(s)), None)
    if not suffix:
        raise ValueError(f"Expected CSV or TSV, optionally gzipped: {path}")
    digest = item["sha256"]
    _check_source(digest)
    spec = {k: v for k, v in item.items() if k not in ("source", "file")}
    token = hashlib.sha256(json.dumps([suffix, spec], sort_keys=True).encode()).hexdigest()
    folder = root / "parts" / f"table-v1-{token}"
    reused = folder.exists()
    # On a restart verify both files without unpacking the original.
    if reused:
        if sha256(path) != digest:
            raise ValueError(f"Unexpected SHA-256 for {path}")
        saved = json.loads((folder / "manifest.json").read_text(encoding="utf-8"))
        if saved["spec"] != spec or sha256(folder / "records.parquet") != saved["parquet_sha256"]:
            raise ValueError(f"Table checksum mismatch in {folder}")
    else:
        with tempfile.TemporaryDirectory(dir=scratch) as tmp, tempfile.TemporaryDirectory(
            dir=folder.parent, prefix=".pending-table-"
        ) as pending:
            local = Path(tmp) / ("input" + suffix)
            if _copy_and_hash(path, local) != digest:
                raise ValueError(f"Unexpected SHA-256 for {path}")
            parquet = Path(tmp) / "records.parquet"
            rows = _convert(local, parquet, item, scratch)
            sha = _copy_and_hash(parquet, Path(pending) / "records.parquet")
            saved = {"spec": spec, "rows": rows, "parquet_sha256": sha}
            (Path(pending) / "manifest.json").write_text(json.dumps(saved, indent=2) + "\n", encoding="utf-8")
            Path(pending).rename(folder)
    return {
        **item, "file": str(path), "part": folder.name, "rows": saved["rows"],
        "parquet_sha256": saved["parquet_sha256"],
    }, reused


def check_references(db, tables):
    """An absent target is an error. A parent without children is valid."""
    keys = {"records": ["record_id"], **{t["name"]: t["key"] for t in tables}}
    for table in tables:
        name = table["name"]
        for ref in table.get("references", []):
            parent = ref["table"]
            pairs = zip(ref["columns"], keys[parent], strict=True)
            on = " AND ".join(f'c."{a}" = p."{b}"' for a, b in pairs)
            if db.execute(f'SELECT 1 FROM "{name}" c ANTI JOIN "{parent}" p ON {on} LIMIT 1').fetchone():
                raise ValueError(f"Unmatched reference from {name} to {parent}")
    if "regions" in keys and db.execute("""
        SELECT 1 FROM regions JOIN region_status USING (record_id)
        WHERE region_status.status <> 'PASS' LIMIT 1
    """).fetchone():
        raise ValueError("Region reported without successful processing")


def region_counts(db):
    """Report zero only for processed records in a complete set of summaries."""
    db.execute("""
        CREATE VIEW region_counts AS
        WITH totals AS (SELECT record_id, count(*) AS n FROM regions GROUP BY record_id)
        SELECT r.record_id, s.status,
               CASE WHEN s.status = 'PASS' THEN coalesce(t.n, 0) END AS predicted_regions
        FROM records r
        LEFT JOIN region_status s USING (record_id)
        LEFT JOIN totals t USING (record_id)
    """)
