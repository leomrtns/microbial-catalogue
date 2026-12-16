"""Assemble a cumulative ATB metadata catalogue and register existing PanMAN files."""

import csv
import fcntl
import gzip
import json
import tempfile
import tomllib
from contextlib import contextmanager
from pathlib import Path

from .catalogue import _check_source, _session, snapshot
from .tables import check_references, check_tables, import_table, region_counts, sha256 as _sha256


# Extend this list only after checking that a release adds new assembly IDs.
RELEASES = ("r0.2", "2024-08", "2025-05")
# Bump when the meaning of a saved partition changes, independently of the CLI.
FORMAT = "metadata-v1"


def _read_plan(plan):
    """Check coverage before doing any work on the external disk."""
    with plan.open("rb") as stream:
        config = tomllib.load(stream)
    if config.keys() - {"metadata", "panman", "table"}:
        raise ValueError("Unexpected top-level setting in the collection plan")
    tables = config.get("table", [])
    check_tables(tables)
    parts, archives = config.get("metadata", []), config.get("panman", [])
    labels = []
    for kind, group in (("metadata", parts), ("panman", archives)):
        if not isinstance(group, list):
            raise ValueError("Use [[metadata]] and optional [[panman]] tables")
        for item in group:
            fields = {"file", "source", "releases", "sha256"}
            if kind == "panman":
                fields.add("label")
            if not isinstance(item, dict) or item.keys() - fields:
                raise ValueError("Unexpected field in collection plan")
            for name in fields - {"releases", "sha256"}:
                if not isinstance(item.get(name), str) or not item[name].strip():
                    raise ValueError(f"Missing or empty {name}")
            releases = item.get("releases")
            if not isinstance(releases, list) or not releases or any(r not in RELEASES for r in releases):
                raise ValueError("Expected a nonempty releases list of documented ATB batches")
            if len(set(releases)) != len(releases):
                raise ValueError("Repeated release in one entry")
            if "label" in item:
                labels.append(item["label"])
    covered = tuple(r for part in parts for r in part["releases"])
    if len(covered) < 2 or covered != RELEASES[:len(covered)]:
        raise ValueError("Cover r0.2 and 2024-08, then optionally 2025-05, exactly once in order")
    if len(set(labels)) != len(labels):
        raise ValueError("PanMAN labels must be unique")
    if any(r not in covered for a in archives for r in a["releases"]):
        raise ValueError("PanMAN references a release outside metadata coverage")
    return parts, archives, covered, tables


def _check_digest(item, digest, path):
    if item.get("sha256", digest) != digest:
        raise ValueError(f"Unexpected SHA-256 for {path}")


def _convert_tsv(source, output):
    """Adapt a gzipped ATB metadata table to the snapshot CSV contract."""
    with gzip.open(source, "rt", encoding="utf-8-sig", newline="") as src, output.open(
        "x", encoding="utf-8", newline=""
    ) as dest:
        reader = csv.reader(src, delimiter="\t", strict=True)
        header = next(reader, [])
        if not header or header[0] not in ("genome", "record_id"):
            raise ValueError("Expected genome or record_id as first TSV column")
        writer = csv.writer(dest)
        writer.writerow(["record_id", *header[1:]])
        # Leave values such as NA untouched. Missing-value conventions vary by source.
        writer.writerows(reader)


def _partition(item, parent, root, scratch):
    """Reuse a checked partition even if a later step of the previous run failed."""
    path = (parent / item["file"]).resolve(strict=True)
    digest = _sha256(path)
    _check_source(digest)
    _check_digest(item, digest, path)
    layout = "tsv" if path.name.endswith(".tsv.gz") else "csv"
    folder = root / "parts" / f"{FORMAT}-{layout}-{digest}"
    reused = folder.exists()
    if reused:
        saved = json.loads((folder / "manifest.json").read_text(encoding="utf-8"))
        if _sha256(folder / "records.parquet") != saved["parquet_sha256"]:
            raise ValueError(f"Parquet checksum mismatch in {folder}")
    elif layout == "tsv":
        with tempfile.TemporaryDirectory(dir=scratch) as tmp:
            local = Path(tmp) / "metadata.csv"
            _convert_tsv(path, local)
            if _sha256(path) != digest:
                raise ValueError(f"Source changed during conversion: {path}")
            saved = snapshot(local, folder, scratch)
    else:
        saved = snapshot(path, folder, scratch)
    if "source_batch" in saved["missing"]:
        raise ValueError("source_batch is reserved for provenance")
    if layout == "csv" and saved["source_sha256"] != digest:
        raise ValueError(f"CSV checksum mismatch in {folder}")
    return {
        **item, "file": str(path), "sha256": digest, "rows": saved["rows"],
        "part": folder.name, "parquet_sha256": saved["parquet_sha256"],
    }, reused


def _archive(item, parent, previous, verify):
    """Register an opaque file without copying or decoding the archive."""
    path = (parent / item["file"]).resolve(strict=True)
    if not path.is_file() or not path.stat().st_size:
        raise ValueError(f"Expected a nonempty archive: {path}")

    def signature():
        stat = path.stat()
        return [stat.st_dev, stat.st_ino, stat.st_size, stat.st_mtime_ns, stat.st_ctime_ns]

    # Avoid rereading large external files on a normal restart. A full audit
    # bypasses this local filesystem shortcut and checks the prior hash too.
    before = signature()
    old = previous.get(item["label"])
    reused = bool(old and old["file"] == str(path) and old["stat"] == before and not verify)
    digest = old["sha256"] if reused else _sha256(path)
    if before != signature():
        raise ValueError(f"Archive changed during registration: {path}")
    _check_digest(item, digest, path)
    if old and old["sha256"] != digest:
        raise ValueError("PanMAN bytes changed under an existing label. Use a new label.")
    return {**item, "file": str(path), "sha256": digest, "bytes": before[2], "stat": before}, reused


def _views(db, root, manifest):
    """Keep ATB counts independent of auxiliary sources and one-to-many links."""
    queries = []
    for i, part in enumerate(manifest["metadata"]):
        file = root / "parts" / part["part"] / "records.parquet"
        relation = db.read_parquet(str(file))
        relation.create_view(f"part_{i}")
        # Releases come exclusively from RELEASES. Aggregate files have no
        # per-row batch label, so report their entire span without guessing.
        span = "+".join(part["releases"]).replace("'", "''")
        queries.append(f"SELECT '{span}' AS source_batch, * FROM part_{i}")
    db.execute("CREATE VIEW records AS " + " UNION ALL BY NAME ".join(queries))
    for table in manifest.get("tables", []):
        file = root / "parts" / table["part"] / "records.parquet"
        db.read_parquet(str(file)).create_view(table["name"])
    if any(t["name"] == "regions" for t in manifest.get("tables", [])):
        region_counts(db)
    db.execute("""CREATE TEMP TABLE panman (
        label VARCHAR, source VARCHAR, releases VARCHAR[], file VARCHAR, sha256 VARCHAR, bytes BIGINT
    )""")
    for archive in manifest["panman"]:
        db.execute("INSERT INTO panman VALUES (?, ?, ?, ?, ?, ?)", [
            archive[k] for k in ("label", "source", "releases", "file", "sha256", "bytes")
        ])


@contextmanager
def open_collection(root, scratch=None):
    """Query the last published catalogue without reopening the original inputs."""
    root = Path(root)
    manifest = json.loads((root / "catalogue.json").read_text(encoding="utf-8"))
    with _session(scratch) as (db, _):
        _views(db, root, manifest)
        yield db


def _validate_ids(root, old, manifest, scratch):
    """An increment may add records, but even a revised export must retain earlier IDs."""
    parts = manifest["metadata"]
    if parts == old.get("metadata"):
        return
    retained = {part["part"] for part in parts}
    replaced = [part for part in old.get("metadata", []) if part["part"] not in retained]
    # A single new partition already passed snapshot's uniqueness check.
    if len(parts) == 1 and not replaced:
        return
    with _session(scratch) as (db, _):
        _views(db, root, manifest)
        if len(parts) > 1:
            overlap = db.execute("SELECT count(*) != count(DISTINCT record_id) FROM records")
            if overlap.fetchone()[0]:
                raise ValueError("Overlapping record IDs across metadata partitions")
        # Compare only superseded partitions. On a normal append there are none.
        for part in replaced:
            prior = root / "parts" / part["part"] / "records.parquet"
            missing = db.execute("""
                SELECT 1 FROM read_parquet(?) AS prior
                ANTI JOIN records USING (record_id) LIMIT 1
            """, [str(prior)])
            if missing.fetchone():
                raise ValueError("New metadata would remove previously published record IDs")


def collect(plan: Path, root: Path, scratch=None, verify=False, *, keep_metadata=False):
    """Publish a new manifest only when every declared input passes its checks."""
    plan, root = Path(plan), Path(root)
    parts, archives, covered, tables = _read_plan(plan)
    root.mkdir(parents=True, exist_ok=True)
    with (root / ".lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        current = root / "catalogue.json"
        old = json.loads(current.read_text(encoding="utf-8")) if current.exists() else {}
        # A fixed study can add tables to a matching collection, but must not
        # replace richer metadata just because the assembly IDs also match.
        if keep_metadata and old:
            identity = ("releases", "source", "sha256")
            existing = [[p[k] for k in identity] for p in old["metadata"]]
            if existing != [[p.get(k) for k in identity] for p in parts]:
                raise ValueError("Existing metadata differ from the study. Use a new catalogue directory.")
        if set(old.get("releases", [])) - set(covered):
            raise ValueError("Cannot drop an existing release from this collection")
        previous = {a["label"]: a for a in old.get("panman", [])}
        if previous.keys() - {a["label"] for a in archives}:
            raise ValueError("Cannot drop a registered PanMAN from this collection")
        prior = {t["name"]: t for t in old.get("tables", [])}
        if prior.keys() - {t["name"] for t in tables}:
            raise ValueError("Cannot drop a published table from this collection")
        manifest = {"format": FORMAT, "releases": list(covered), "metadata": [], "panman": []}
        reused_parts = reused_archives = 0
        for item in parts:
            part, reused = _partition(item, plan.parent, root, scratch)
            manifest["metadata"].append(part)
            reused_parts += reused
        for item in archives:
            entry, reused = _archive(item, plan.parent, previous, verify)
            manifest["panman"].append(entry)
            reused_archives += reused
        if len({a["sha256"] for a in manifest["panman"]}) != len(archives):
            raise ValueError("Same PanMAN file registered twice")

        _validate_ids(root, old, manifest, scratch)
        reused_tables = 0
        if tables:
            # A new edition gets its own name. Never silently replace an earlier
            # set of relationships, even if its row count stays the same.
            manifest["tables"] = []
            for item in tables:
                entry, reused = import_table(item, plan.parent, root, scratch)
                previous_table = prior.get(entry["name"])
                fixed = ("part", "source", "rows", "parquet_sha256")
                if previous_table and any(previous_table[k] != entry[k] for k in fixed):
                    raise ValueError(f"Cannot redefine published table {entry['name']}")
                manifest["tables"].append(entry)
                reused_tables += reused
            if manifest["tables"] != old.get("tables") or manifest["metadata"] != old.get("metadata"):
                with _session(scratch) as (db, _):
                    _views(db, root, manifest)
                    check_references(db, manifest["tables"])
        manifest["rows"] = sum(p["rows"] for p in manifest["metadata"])
        changed = manifest != old
        if changed:
            # Same-filesystem replacement keeps the previous publication
            # readable through a failed or interrupted build.
            with tempfile.TemporaryDirectory(dir=root) as tmp:
                pending = Path(tmp) / "catalogue.json"
                pending.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
                pending.replace(current)
        report = {
            "published": changed, "releases": list(covered), "records": manifest["rows"],
            "parts_built": len(parts) - reused_parts, "parts_reused": reused_parts,
            "archives_hashed": len(archives) - reused_archives, "archives_reused": reused_archives,
        }
        if tables:
            report.update(tables_built=len(tables) - reused_tables, tables_reused=reused_tables,
                          table_rows={t["name"]: t["rows"] for t in manifest["tables"]})
        return report
