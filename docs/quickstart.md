# Run the pilot
A study may need just one column from a table that took hours to obtain. A checked local copy makes it possible to revisit that choice while retaining the evidence for the original selection. The metadata pilot for healthcare studies stores AllTheBacteria (ATB) metadata, Genome Taxonomy Database (GTDB) classifications and published links between MITE enzyme entries and MIBiG clusters in separate Parquet tables. It reuses completed partitions and records the provenance of existing PanMAN archives.
## Metadata pilot
The pilot uses DuckDB, an embedded analytical database described by [Raasveldt and Mühleisen (2019)](#ref-raasveldt-2019). Use a small set of actual metadata records to check that an import preserves the original values, missing fields and provenance. Keep each version as a separate Parquet snapshot.

To repeat the published study, [build the linked tables](catalogue.md#reproduce-the-linked-tables) after installing DuckDB. For a smaller pilot, start with a few rows from an actual metadata export. The pilot can run offline once the source files are available.
## Install
Use Python 3.11 or newer on Linux. Run these commands in the repository root. The directory `.venv` keeps the pilot’s dependencies separate from the system installation. Activation selects the copy of Python in that directory for the current shell.

```sh
# Create an isolated Python environment and activate it in this shell.
python3 -m venv .venv
. .venv/bin/activate
# Install the packages required by the pilot in that environment.
python -m pip install -r pilot/requirements.txt
```
### Check the installation offline
The repository includes published test data and open tables. With the virtual environment active, run these checks from the repository root. The commands use local files only.

```sh
# Exercise the snapshot, collection, download and reporting code.
python -m unittest discover -s tests -v

# Preserve the source and write the snapshot to a fresh directory.
checkdir="$(mktemp -d)"
python -m pilot snapshot tests/data/dated_records.csv "$checkdir/v1"
python -m pilot compare "$checkdir/v1" "$checkdir/v1"
```

The tests should finish with `OK`. Comparing the snapshot with itself checks that the saved table can be read and its checksum verified. Expect as many shared identifiers as there are data rows in `dated_records.csv` and no differences. These identifiers give row positions within the published extract. Use stable identifiers for comparisons between independent exports.
## Choose a small input
A preview of a European Nucleotide Archive (ENA) table is useful for inspecting its format before a larger import.

| What you have | What you can check |
| --- | --- |
| A CSV with stable record IDs | Import the table and inspect field coverage. |
| A preview from a downloaded ENA table | Check column formats and inspect the selected values. |
| Two versions of a table with the same ID scheme | Count changes, additions and removals. |

Preview IDs describe row positions in a file. They cannot establish whether two releases contain the same observation.

Use your own CSV with a `record_id` column or a reviewed `metadata-preview.csv` from the [public metadata guide](download.md). If you already have a preview, you can use it directly.

The downloader fetches each selected file in full before saving up to 50 rows from the table for the preview.
### Save the snapshot
Point the command at your input CSV and a new directory.

```sh
# Save the existing preview as a checked Parquet table in a new directory.
python -m pilot snapshot ../atb-metadata/metadata-preview.csv ../preview-v1
```

The command prints the manifest. Check the source filename, SHA-256 digest, row count and missing fields against your export. Keep the original CSV and any accompanying `metadata-summary.json` together. That summary describes the full source tables, so its counts will usually exceed those in the preview.
### Trace a result
Each [snapshot](snapshots.md) includes a JSON manifest with the source filename, import time, checksums and counts. Keep the source details with the snapshot. The source guide explains the difference between release dates and metadata retrieval dates.
### Current scope
The [empirical studies](results.md) include a reproducibility section for each report. The [study directory](https://github.com/leomrtns/microbial-catalogue/tree/main/studies) identifies the data files, queries and offline checks. The pilot can validate tables of occurrence and region identifiers supplied separately. Reading Bakta annotations and establishing identity across the chosen gene families remain future work.
## Use an external hard drive
If the source or output lives on a USB drive, choose an existing directory on the laptop's internal disk for temporary files. The example below assumes your home directory is on the internal disk.

```sh
# Create a directory for temporary files on the internal disk.
mkdir -p "$HOME/.cache/catalogue-pilot"
# Use local temporary storage while writing the snapshot to its own directory.
python -m pilot --scratch "$HOME/.cache/catalogue-pilot" snapshot ../atb-metadata/metadata-preview.csv ../preview-usb
```

The scratch directory and output destination are independent. For each import, allow local room for the source CSV, compressed output and any temporary DuckDB files. Comparison stages both compressed versions. The default scratch location follows Python's temporary directory settings. On some Linux installations this can be a RAM filesystem.
## References
<a id="ref-raasveldt-2019"></a>Raasveldt and Mühleisen (2019). DuckDB: an embeddable analytical database. *Proceedings of SIGMOD, 1981–1984*. [doi:10.1145/3299869.3320212](https://doi.org/10.1145/3299869.3320212)
