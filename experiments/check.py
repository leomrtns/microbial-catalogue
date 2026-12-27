"""Reconcile the archived reports with the tables in the handbook, offline."""

import csv
import json
import subprocess
import sys
from collections import Counter
from pathlib import Path

EXPERIMENTS = Path(__file__).resolve().parent
ROOT = EXPERIMENTS.parent
ATB = EXPERIMENTS / "atb-202408"
LINKED = EXPERIMENTS / "linked-metadata"


def check(condition, message):
    if not condition:
        raise ValueError(message)


def read_csv(path):
    with path.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def check_atb(book):
    """Recover all four cells from the yearly counts, including the undated group."""
    report = json.loads((ATB / "outputs.json").read_text(encoding="utf-8"))
    total = report["full_metadata"]["rows"]
    years = {}
    counts = Counter()
    for row in read_csv(ATB / "coverage_by_year.csv"):
        year = row["collection_year"]
        check(year not in years, f"Duplicate collection year {year}")
        n = int(row["assemblies"])
        known = int(row["country_recorded"])
        unknown = int(row["country_missing"])
        check(n == known + unknown, f"Unbalanced counts for {year}")
        years[year] = n, known, unknown
        counts[True, year != "NA"] += known
        counts[False, year != "NA"] += unknown

    check(sum(counts.values()) == total == report["full_metadata"]["distinct_record_ids"],
          "The annual totals disagree with the ATB manifest")
    joint = read_csv(ATB / "coverage.csv")
    check(len(joint) == len(counts) == 4, "Expected four combinations of country and year")
    for (country, dated), n in counts.items():
        c, d = ("Yes" if field else "No" for field in (country, dated))
        check(dict(country_recorded=c.lower(), year_recorded=d.lower(), assemblies=str(n)) in joint,
              f"Joint counts disagree for country={c}, year={d}")
        check(f"| {c} | {d} | {n:,} | {n/total:.2%} |" in book, f"Update joint coverage row {c}, {d}")

    # Compare the years on either side of the archived selection.
    selected = report["country_year_2020"]
    check(years["2020"][1] == selected["rows"] == selected["distinct_record_ids"],
          "The recorded selection size disagrees with the annual table")
    for year in ("2019", "2020", "2021"):
        n, known, missing = years[year]
        check(f"| {year} | {n:,} | {known:,} | {missing:,} | {known/n:.2%} |" in book,
              f"Update annual coverage row {year}")
        check(f'--share: {missing/n:.3%}"><span>{year}</span> <strong>{missing/n:.2%}</strong>' in book,
              f"Update missing country figure for {year}")
    for has_country, label in ((True, "recorded"), (False, "missing")):
        dated = counts[has_country, True]
        share = dated / (dated + counts[has_country, False])
        check(f'--share: {share:.3%}"><span>Country {label}</span> <strong>{share:.2%}</strong>' in book,
              f"Update recorded year figure for country {label}")
    print(f"ATB aggregates agree for {total:,} assemblies, including {years['NA'][0]:,} undated.")


def check_surveillance(book):
    """The projection retains groups, so only their relative sizes can be checked."""
    groups = read_csv(EXPERIMENTS / "example-data/study_counts.csv")
    totals = [sum(int(row[col]) for row in groups) for col in ("surveillance", "research", "unknown")]
    largest = max(int(row["surveillance"]) for row in groups)
    section = book.split("## Representation of surveillance studies", 1)[1].split("\n#", 1)[0]
    for value in [len(groups), sum(totals), *totals, largest]:
        check(f"{value:,}" in section, "Update the study totals")
    check(f"{largest / totals[0]:.2%}" in section, "Update the largest share of surveillance counts")
    print(f"Surveillance totals agree across {len(groups)} groups.")


def check_linked(book):
    """Reuse the pilot's open-data audit and byte comparisons of SQL results."""
    tests = EXPERIMENTS / "metadata_pilot/tests"
    subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", tests, "-p", "test_expanded.py"],
                   cwd=ROOT, check=True)
    audit = json.loads((LINKED / "audit.json").read_text(encoding="utf-8"))
    for name, table in audit.items():
        check(f"| `{name}` | {table['rows']:,} |" in book, f"Update linked metadata row {name}")
    rows = sum(table["rows"] for table in audit.values())
    check(f"{rows:,}" in book, "Update audited row count")

    # Count the overlap directly from the links, independently of the SQL report.
    statuses = {r["mite_id"]: r["status"] for r in read_csv(LINKED / "mite_entries.csv")}
    groups = {"active": set(), "retired": set()}
    for pair in read_csv(LINKED / "mibig_links.csv"):
        groups[statuses[pair["mite_id"]]].add(pair["mibig_id"])
    print(f"Checked the archived audit for {rows:,} rows and reproduced GTDB and MITE summaries.")
    print(f"MIBiG accessions shared across status groups: {len(groups['active'] & groups['retired'])}.")
    print("The individual ATB records are external. Their source values were not checked.")


if __name__ == "__main__":
    chapter = (ROOT / "docs/results.md").read_text(encoding="utf-8")
    check_atb(chapter)
    check_surveillance(chapter)
    check_linked(chapter)
