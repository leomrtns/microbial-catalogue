"""Extract identifiers and citations from the published MITE 1.33 metadata."""

import argparse
import csv
import hashlib
import io
import json
import tempfile
from pathlib import Path


# https://github.com/mite-standard/mite_data/tree/5efda2149582c700da6ce68b05282c428bbb7018/mite_data
# Local names distinguish metadata/summary.csv from mibig/metadata.json.
SHA256 = {
    "mite-summary.csv": "fbe268dc42f5bce6b5ca3e2dd9f7731c612ae9c4b97e8e0935f986612c7d2bfa",
    "metadata_mibig.json": "dc4c1f08d8f0d38d626394b57c539b670729e1670c36d3077f786c44b008a663",
    "mibigver.json": "4f2f01b1ce097c6d3b24abfb76e6531f672723780b34db4e241676df7287cc44",
}


def _read(directory, name):
    # These small exports fit in memory. Parse the exact bytes we verified.
    path = directory / name
    data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != SHA256[name]:
        raise ValueError(f"Unexpected SHA-256 for {path}")
    return data.decode("utf-8")


def project(directory: Path, output: Path) -> dict:
    """Publish three related CSV files together, retaining retired entries."""
    if output.exists() or output.is_symlink():
        raise FileExistsError(output)
    summary = _read(directory, "mite-summary.csv")
    index = json.loads(_read(directory, "metadata_mibig.json"))
    reference = json.loads(_read(directory, "mibigver.json"))
    if index["version_mite_data"] != "1.33" or reference["version"] != "4.0.1":
        raise ValueError("Expected MITE 1.33 and its MIBiG 4.0.1 reference")

    entries = {}
    for row in csv.DictReader(io.StringIO(summary, newline="")):
        accession = row["accession"]
        if not accession or accession in entries:
            raise ValueError("Empty or duplicate MITE accession")
        entries[accession] = row["status"]

    links, references = set(), {}
    for cluster, records in index["entries"].items():
        for record in records:
            accession = record["mite_accession"]
            if accession not in entries or record["enzyme_ids"]["mibig"] != cluster:
                raise ValueError(f"Inconsistent MITE link for {cluster} and {accession}")
            pair = (cluster, accession)
            if pair in links:
                raise ValueError(f"Duplicate MITE link for {cluster} and {accession}")
            links.add(pair)
            # Three source strings end in a space. Keep each verbatim beside
            # its trimmed key so that both counting conventions can be checked.
            for citation in record["enzyme_refs"]:
                key = (*pair, citation.strip())
                if not key[-1] or key in references:
                    raise ValueError(f"Empty or duplicate citation for {cluster} and {accession}")
                references[key] = citation

    tables = {
        "mite_entries.csv": (("mite_id", "status"), entries.items()),
        "mibig_links.csv": (("mibig_id", "mite_id"), links),
        "link_references.csv": (
            ("mibig_id", "mite_id", "reference_id", "reference_raw"),
            [(*key, raw) for key, raw in references.items()],
        ),
    }
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=output.parent) as tmp:
        pending = Path(tmp) / "tables"
        pending.mkdir()
        for name, (header, rows) in tables.items():
            with (pending / name).open("x", encoding="utf-8", newline="") as stream:
                # Keep significant trailing whitespace inside CSV quotes.
                quoting = csv.QUOTE_ALL if name == "link_references.csv" else csv.QUOTE_MINIMAL
                writer = csv.writer(stream, quoting=quoting, lineterminator="\n")
                writer.writerow(header)
                writer.writerows(sorted(rows))
        pending.rename(output)
    return {name: len(rows) for name, (_, rows) in tables.items()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="directory containing " + ", ".join(SHA256))
    parser.add_argument("output", type=Path, help="new directory for the three CSV files")
    args = parser.parse_args()
    try:
        print(json.dumps(project(args.directory, args.output), indent=2))
    except (OSError, ValueError, csv.Error) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
