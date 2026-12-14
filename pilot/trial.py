"""Offline checks using published summaries, test fixtures and optional simulated data."""

import json
import tempfile
import time
from pathlib import Path

from .catalogue import _session, compare, snapshot

DATA = Path(__file__).with_name("data")
BASE = 1_932_812
INCREMENT = 507_565


def _simulated_version(rows: int, output: Path, scratch: Path | None) -> dict:
    """Invent administrative values. Only the number of rows comes from ATB."""
    with tempfile.TemporaryDirectory(dir=scratch) as tmp:
        csv = Path(tmp) / "simulation.csv"
        with _session(scratch) as (db, _):
            # 1-based IDs. In v2 the first three rows of each hundred have
            # a field filled, lost and changed, respectively.
            db.execute(f"""
                COPY (
                    SELECT 'sim-' || i AS record_id,
                           CASE WHEN i <= {BASE} THEN 'base' ELSE 'increment' END AS dataset,
                           CASE
                               WHEN {rows} > {BASE} AND i % 100 IN (1, 3) THEN 'revised'
                               WHEN {rows} > {BASE} AND i % 100 = 2 THEN NULL
                               WHEN i % 10 = 1 THEN NULL
                               ELSE 'region-' || (i % 73)
                           END AS region,
                           DATE '2000-01-01' + (i % 7305)::INTEGER AS collection_date
                    FROM range(1, {rows + 1}) t(i)
                ) TO ? (FORMAT CSV, HEADER)
            """, [str(csv)])
        start = time.perf_counter()
        result = snapshot(csv, output, scratch)
        result["import_seconds"] = round(time.perf_counter() - start, 3)
        return result


def _scale_test(output: Path, scratch: Path | None) -> dict:
    first, second = output / "simulated-1", output / "simulated-2"
    baseline = _simulated_version(BASE, first, scratch)
    expanded = _simulated_version(BASE + INCREMENT, second, scratch)
    start = time.perf_counter()
    changes = compare(first, second, scratch)
    seconds = round(time.perf_counter() - start, 3)
    # For 1,932,812 rows, each of positions 1, 2 and 3 occurs 19,329 times.
    if (
        (changes["shared"], changes["added"], changes["removed"]) != (BASE, INCREMENT, 0)
        or changes["fields"]["region"] != dict(filled=19_329, lost=19_329, changed=19_329)
        or any(any(changes["fields"][key].values()) for key in ("dataset", "collection_date"))
    ):
        raise ValueError(f"Unexpected simulated revision counts: {changes}")
    return dict(before=baseline, after=expanded, compare_seconds=seconds, changes=changes)


def run(output: Path, scratch: Path | None = None, scale: bool = False) -> dict:
    """Build and validate the demonstration in a fresh directory."""
    output.mkdir(parents=True, exist_ok=False)
    manifests = {
        name: snapshot(DATA / f"{name}.csv", output / name, scratch)
        for name in ("inventory", "study_counts", "samples")
    }
    with _session(scratch) as (db, _):
        for name in manifests:
            db.read_parquet(str(output / name / "records.parquet")).create_view(name)
        purposes = db.execute("""
            SELECT sum(unknown::BIGINT), sum(research::BIGINT), sum(surveillance::BIGINT)
            FROM study_counts
        """).fetchone()
        inventory = dict(db.execute("""
            SELECT project_group, count(*) FROM inventory GROUP BY project_group
        """).fetchall())
        labels = dict(db.execute("SELECT dataset, count(*) FROM samples GROUP BY dataset").fetchall())

    if purposes != (517_503, 589_437, 974_978) or manifests["study_counts"]["rows"] != 20:
        raise ValueError("Published figure counts did not reconcile")
    if inventory != {"named": 580, "unknown": 437, "mixed": 251}:
        raise ValueError("Inventory group counts did not reconcile")
    if labels != {"661k": 7, "r0.2": 5, "Incr_release.202408": 4, "Incr_release.202505": 4}:
        raise ValueError("Synthetic ATB fixture did not reconcile")
    report = {
        "published_figure_counts": dict(zip(("unknown", "research", "surveillance"), purposes)),
        "inventory_entries": inventory,
        "synthetic_fixture_rows": labels,
    }
    if scale:
        report["simulation"] = _scale_test(output, scratch)
    (output / "report.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    return report
