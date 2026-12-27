"""Download ATB's public ENA metadata snapshots and report field coverage."""

import argparse
import csv
import hashlib
import json
import shutil
import sys
import tempfile
import urllib.request
from http.client import HTTPException
from pathlib import Path
from urllib.parse import urlsplit

import duckdb


# Source: AllTheBacteria/atb-cli, cce6a82, internal/sources/sources.go.
# These are independent metadata snapshots, not incremental assembly releases.
SOURCES = {
    "2024-08-01": ("ena_20240801.parquet", "69c51f002e72f67915145d0e"),
    "2024-06-25": ("ena_20240625.parquet", "69c51ec99ce80b96ac54cd08"),
    "661k": ("ena_661k.parquet", "69c51f57376eb79a651d2d83"),
}
FIELDS = (
    "country", "collection_date", "instrument_platform", "instrument_model",
    "study_accession", "isolation_source", "host",
)
REPORT = "metadata-summary.json"
PREVIEW = "metadata-preview.csv"
PREVIEW_FIELDS = ("country", "collection_date", "instrument_platform")


class HTTPSRedirects(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        if urlsplit(newurl).scheme != "https":
            raise ValueError("Refusing a non-HTTPS download redirect")
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def download(url: str, path: Path) -> str:
    """Stream once into a temporary file. Never retry a denial."""
    digest = hashlib.sha256()
    opener = urllib.request.build_opener(HTTPSRedirects())
    with opener.open(url, timeout=90) as response, path.open("xb") as stream:
        if response.status != 200:
            raise ValueError(f"Unexpected HTTP status {response.status}")
        length = response.headers.get("Content-Length")
        if length and int(length) > shutil.disk_usage(path.parent).free:
            raise OSError(f"Insufficient disk space for {length} bytes")
        while chunk := response.read(1024 * 1024):
            if stream.tell() == 0 and not chunk.startswith(b"PAR1"):
                raise ValueError("Expected a Parquet file. Check the source in the ATB guide.")
            stream.write(chunk)
            digest.update(chunk)
        if length and stream.tell() != int(length):
            raise ValueError(f"Incomplete response ({stream.tell()} of {length} bytes)")
    return digest.hexdigest()


def profile(db, path: Path, key: str, preview=None) -> dict:
    """Return aggregate counts only. Preserve the original table unchanged."""
    table = db.read_parquet(str(path))
    columns = set(table.columns)
    if "run_accession" not in columns or not columns.intersection(FIELDS):
        raise ValueError("Expected an ENA run table with administrative metadata")
    table.create_view("observations", replace=True)
    available = [name for name in FIELDS if name in columns]
    if preview is not None:
        # Fixed projection, in file order. Ordinals describe the preview only.
        selected = [f'"{name}"' if name in columns else "NULL" for name in PREVIEW_FIELDS]
        sql = f"SELECT {', '.join(selected)} FROM observations LIMIT 50"
        for i, row in enumerate(db.execute(sql).fetchall(), 1):
            preview.append([f"{key}-{i:02d}", key, *row])
    # Use only fixed field names. Nulls and empty strings are missing.
    expressions = [f"""nullif(trim("{name}"::VARCHAR), '') AS "{name}" """ for name in available]
    counts = [f'count("{name}")' for name in available]
    both = {"country", "collection_date"} <= columns
    if both:
        counts.append("count(*) FILTER (WHERE country IS NOT NULL AND collection_date IS NOT NULL)")
    if "collection_date" in columns:
        for pattern in ("[0-9]{4}", "[0-9]{4}-[0-9]{2}", "[0-9]{4}-[0-9]{2}-[0-9]{2}"):
            counts.append(f"count(*) FILTER (WHERE regexp_full_match(collection_date, '{pattern}'))")
    rows, *values = db.execute(f"""
        WITH cleaned AS (SELECT {', '.join(expressions)} FROM observations)
        SELECT count(*), {', '.join(counts)} FROM cleaned
    """).fetchone()
    if not rows:
        raise ValueError("Empty ENA metadata file")
    present = dict.fromkeys(FIELDS)
    present.update(zip(available, values))
    formats = None
    if "collection_date" in columns:
        year, month, day = values[-3:]
        formats = dict(year=year, month=month, day=day,
                       other=present["collection_date"] - year - month - day)
    return {
        "rows": rows,
        "nonblank": present,
        "country_and_date": values[len(available)] if both else None,
        "date_formats": formats,
    }


def collect(folder: Path, snapshots: list[str], *, offline=False, preview=False) -> dict:
    """Keep validated files across runs. Publish the summary only on success."""
    folder.mkdir(parents=True, exist_ok=True)
    report = folder / REPORT
    known = {}
    if report.exists():
        previous = json.loads(report.read_text(encoding="utf-8"))
        if not isinstance(previous, dict) or previous.get("format") != "atb-metadata-v1":
            raise ValueError(f"Unrecognised existing report {report}")
        known = previous["files"]
    result = {}
    examples = []
    with tempfile.TemporaryDirectory(dir=folder) as tmp, duckdb.connect(
        config={"threads": 2, "memory_limit": "512MB", "temp_directory": tmp}
    ) as db:
        for key in snapshots:
            name, osf_id = SOURCES[key]
            target = folder / name
            cached = target.exists()
            if not cached and offline:
                raise FileNotFoundError(f"Offline mode requires {target}")
            print(f"{'Checking' if cached else 'Downloading'} {name}", file=sys.stderr)
            if cached:
                path = target
                with path.open("rb") as stream:
                    digest = hashlib.file_digest(stream, "sha256").hexdigest()
                if name in known and digest != known[name]["sha256"]:
                    raise ValueError(f"{name} differs from the previous report. Check your copy.")
            else:
                path = Path(tmp) / name
                digest = download(f"https://osf.io/download/{osf_id}/", path)
            info = profile(db, path, key, examples if preview else None)
            if not cached:
                path.rename(target)
            result[name] = dict(snapshot=key, sha256=digest, bytes=target.stat().st_size, **info)
        summary = {"format": "atb-metadata-v1", "files": result}
        pending = Path(tmp) / REPORT
        pending.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
        if preview:
            sample = Path(tmp) / PREVIEW
            with sample.open("w", encoding="utf-8", newline="") as stream:
                writer = csv.writer(stream)
                writer.writerow(["record_id", "source_snapshot", *PREVIEW_FIELDS])
                writer.writerows(examples)
            sample.replace(folder / PREVIEW)
        pending.replace(report)
    return summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, help="local directory for metadata and report")
    parser.add_argument("--preview", action="store_true",
                        help="write up to 50 actual country, date and platform rows per file")
    parser.add_argument("--snapshot", choices=SOURCES, action="append",
                        help="select one table (repeatable, default: all three)")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--plan", action="store_true", help="list files without network or disk writes")
    mode.add_argument("--offline", action="store_true", help="only check local files")
    args = parser.parse_args()
    keys = list(dict.fromkeys(args.snapshot or SOURCES))
    if args.plan:
        for key in keys:
            print(key, args.folder / SOURCES[key][0])
        return
    try:
        collect(args.folder, keys, offline=args.offline, preview=args.preview)
    except (OSError, HTTPException, ValueError, duckdb.Error) as exc:
        parser.exit(1, f"Metadata check failed: {exc}\n")
    print(f"Share the summary: {args.folder / REPORT}")
    if args.preview:
        print(f"Review before sharing: {args.folder / PREVIEW}")


if __name__ == "__main__":
    main()
