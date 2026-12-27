# Run the pilot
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
## Check the installation offline
The repository includes [published test data](sources.md#test-data-provenance) and [open tables](results.md#linked-metadata). With the virtual environment active, run these checks from the repository root. The commands use local files only.

```sh
# Exercise the snapshot, collection, download and reporting code.
python -m unittest discover -s tests -v

# Preserve the source and write the snapshot to a fresh directory.
checkdir="$(mktemp -d)"
python -m pilot snapshot tests/data/dated_records.csv "$checkdir/v1"
python -m pilot compare "$checkdir/v1" "$checkdir/v1"
```

The tests should finish with `OK`. The snapshot contains 2,004 rows. Comparing it with itself checks that the saved table can be read and its checksum verified. Expect 2,004 shared identifiers and no differences. These identifiers give row positions within the [published extract](sources.md#date-and-quality-fields). Use stable identifiers for comparisons between independent exports.
## Choose a small input
Use your own [CSV with a record_id column](snapshots.md) or a reviewed `metadata-preview.csv` from the [public metadata guide](download.md). If someone has already shared a preview with you, you only need that CSV for this check.

The downloader takes up to 50 rows from each selected table. It downloads the full selected file before making a preview. Use the preview to check formatting. Its row positions do not support comparisons between releases.
## Save the snapshot
Point the command at your input CSV and a new directory.

```sh
# Save the existing preview as a checked Parquet table in a new directory.
python -m pilot snapshot ../atb-metadata/metadata-preview.csv ../preview-v1
```

The command prints the manifest. Check the source filename, SHA-256 digest, row count and missing fields against your export. Keep the original CSV and any accompanying `metadata-summary.json` together. That summary describes the full source tables, so its counts will usually exceed those in the preview.
## Use an external hard drive
If the source or output lives on a USB drive, choose an existing directory on the laptop's internal disk for temporary files. The example below assumes your home directory is on the internal disk.

```sh
# Create a directory for temporary files on the internal disk.
mkdir -p "$HOME/.cache/catalogue-pilot"
# Use local temporary storage while writing the snapshot to its own directory.
python -m pilot --scratch "$HOME/.cache/catalogue-pilot" snapshot ../atb-metadata/metadata-preview.csv ../preview-usb
```

The scratch directory and output destination are independent. For each import, allow local room for the source CSV, compressed output and any temporary DuckDB files. Comparison stages both compressed versions. The default scratch location follows Python's temporary directory settings. On some Linux installations this can be a RAM filesystem.
