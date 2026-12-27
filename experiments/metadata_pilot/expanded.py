"""Reproduce the linked metadata study using the pinned public sources."""

import argparse
import csv
import errno
import gzip
import json
import platform
import shutil
import tempfile
import tomllib
import urllib.request
from itertools import zip_longest
from pathlib import Path

import duckdb

from . import mite
from .collection import collect, open_collection
from .download_metadata import HTTPSRedirects
from .tables import sha256


PLAN = Path(__file__).resolve().parents[1] / "linked-metadata.toml"
QUERIES = PLAN.parent / "linked-metadata/queries"
RAW = "https://raw.githubusercontent.com"
FORDE = f"{RAW}/FordeGenomics/Metadata_AllTheBacteria/0776371a03c1765caaa49e430f58771c755a2732/202408/output"
TAX = f"{RAW}/pirovc/multitax/5abbccd81a7b3f2d53e54999e28e7e438ca14e73/data/gtdb"
MITE = f"{RAW}/mite-standard/mite_data/5efda2149582c700da6ce68b05282c428bbb7018/mite_data"
MITE_FILES = {
    "mite-summary.csv": "metadata/summary.csv",
    "metadata_mibig.json": "metadata/metadata_mibig.json",
    "mibigver.json": "mibig/metadata.json",
}


def _ensure(path, url, digest, download):
    """Fetch each missing file at most once. Never replace an existing file."""
    if path.exists() or path.is_symlink():
        if sha256(path) != digest:
            raise ValueError(f"Unexpected SHA-256 for {path}")
        return
    if not download:
        raise FileNotFoundError(f"{path} missing. Use --download to fetch the published inputs.")
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=path.parent) as tmp:
        target = Path(tmp) / path.name
        opener = urllib.request.build_opener(HTTPSRedirects())
        with opener.open(url, timeout=120) as response, target.open("xb") as stream:
            shutil.copyfileobj(response, stream, 1024 * 1024)
        if sha256(target) != digest:
            raise ValueError(f"Unexpected SHA-256 from {url}")
        try:
            path.hardlink_to(target)
        except OSError as error:
            # Some portable drives lack hard links. Reserve a new name with
            # exclusive creation before moving the verified bytes into place.
            if error.errno not in (errno.EPERM, errno.ENOTSUP, errno.ENOSYS):
                raise
            path.touch(exist_ok=False)
            target.replace(path)


def prepare(download):
    """Resolve the bundled plan using paths relative to the plan itself."""
    plan = tomllib.loads(PLAN.read_text(encoding="utf-8"))
    tables = {t["name"]: t for t in plan["table"]}
    sources = [(plan["metadata"][0], FORDE), (tables["atb_hq"], FORDE), (tables["gtdb_r232"], TAX)]
    for item, base in sources:
        path = (PLAN.parent / item["file"]).resolve()
        _ensure(path, f"{base}/{path.name}", item["sha256"], download)
    projection = (PLAN.parent / tables["mite_entries"]["file"]).resolve().parent
    for name, remote in MITE_FILES.items():
        _ensure(projection.parent / name, f"{MITE}/{remote}", mite.SHA256[name], download)
    if not projection.exists():
        mite.project(projection.parent, projection)
    # collect checks all three projections against the plan, including on restart.


def _json(path, obj):
    path.write_text(json.dumps(obj, indent=2) + "\n", encoding="utf-8")


def _audit(db, item, name):
    """Compare each field in file order using an independent delimited reader."""
    path = Path(item["file"])
    opener = gzip.open if path.suffix == ".gz" else open
    # The queries below read individual tables, with no joins or aggregation.
    # The only extra column in the base view is its declared release coverage.
    if name == "records":
        res = db.execute("SELECT * EXCLUDE (source_batch) FROM records")
    else:
        res = db.execute(f'SELECT * FROM "{name}"')

    def saved_rows():
        while batch := res.fetchmany(10000):
            yield from batch

    with opener(path, "rt", encoding="utf-8-sig", newline="") as src:
        data = csv.reader(src, delimiter="\t" if ".tsv" in path.suffixes else ",", strict=True)
        columns = item.get("columns") or next(data)
        if name == "records" and columns[0] == "genome":
            columns[0] = "record_id"
        if columns != [field[0] for field in res.description]:
            raise ValueError(f"Unexpected columns for {name}")
        count = 0
        for count, (source, saved) in enumerate(zip_longest(data, saved_rows()), 1):
            if not source or tuple(value or None for value in source) != saved:
                raise ValueError(f"Source mismatch in {name} at data row {count}")
    if count != item["rows"] or sha256(path) != item["sha256"]:
        raise ValueError(f"Unexpected size or digest in {name}")
    return {"rows": count, "mismatches": 0}


def reproduce(root, output, scratch=None, download=False, audit=False):
    """Build twice and publish only aggregates and openly licensed projections."""
    root, output = Path(root), Path(output)
    if output.exists() or output.is_symlink():
        raise FileExistsError(output)
    prepare(download)
    first = collect(PLAN, root, scratch, keep_metadata=True)
    current = root / "catalogue.json"
    before = current.read_bytes()
    restart = collect(PLAN, root, scratch, keep_metadata=True)
    if restart["published"] or restart["tables_built"] or restart["parts_built"] or current.read_bytes() != before:
        raise ValueError("Restart changed the publication or rebuilt a partition")
    manifest = json.loads(before)
    tables = {t["name"]: t for t in manifest["tables"]}
    parts = {"records": manifest["metadata"][0], **tables}
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=output.parent) as tmp:
        report = Path(tmp) / "report"
        report.mkdir()
        _json(report / "initial.json", first)
        _json(report / "restart.json", restart)
        with open_collection(root, scratch) as db:
            if audit:
                _json(report / "audit.json", {name: _audit(db, t, name) for name, t in parts.items()})
            for name in ("atb_quality", "gtdb_coverage", "mite_coverage"):
                sql = (QUERIES / f"{name}.sql").read_text(encoding="utf-8")
                db.sql(sql).write_csv(str(report / f"{name}.csv"), header=True)

        # The Forde exports are excluded from redistribution. Only the GTDB
        # partition and the three CC0 identifier projections are copied.
        for name in ("gtdb_r232", "mite_entries", "mibig_links", "link_references"):
            item = tables[name]
            if name == "gtdb_r232":
                src = root / "parts" / item["part"] / "records.parquet"
                dest, expected = report / "gtdb_r232.parquet", item["parquet_sha256"]
            else:
                src = Path(item["file"])
                dest, expected = report / src.name, item["sha256"]
            shutil.copyfile(src, dest)
            if sha256(dest) != expected:
                raise ValueError(f"Changed file during export: {src}")

        # Omit machine-specific paths. Preserve both input and Parquet hashes.
        _json(report / "outputs.json", {
            "duckdb": duckdb.__version__, "python": platform.python_version(),
            "plan_sha256": sha256(PLAN), "mite_sources": mite.SHA256,
            "partitions": {name: {key: t[key] for key in ("source", "sha256", "rows", "parquet_sha256")}
                           for name, t in parts.items()},
            "files": {p.name: {"bytes": p.stat().st_size, "sha256": sha256(p)} for p in sorted(report.iterdir())},
        })
        if current.read_bytes() != before:
            raise ValueError("Collection changed during reporting")
        report.rename(output)
    return first


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("catalogue", type=Path, help="persistent collection directory")
    parser.add_argument("report", type=Path, help="new results directory")
    parser.add_argument("--scratch", type=Path, help="existing directory for temporary files")
    parser.add_argument("--download", action="store_true", help="fetch missing inputs from GitHub")
    parser.add_argument("--audit", action="store_true", help="compare every saved field with its source")
    args = parser.parse_args()
    try:
        result = reproduce(args.catalogue, args.report, args.scratch, args.download, args.audit)
    except (OSError, ValueError, EOFError, csv.Error, duckdb.Error) as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
