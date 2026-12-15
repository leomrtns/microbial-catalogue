# Run the pilot

Use Python 3.11 or newer on Linux. The three small example tables ship with the repository. The demo needs no network connection once DuckDB is installed.

## Install

From the repository root, create an isolated environment and install the pinned dependency.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r pilot/requirements.txt
```

The measured run used Python 3.12 and DuckDB 1.5.6. Run the following commands from the same directory.

For the real ENA tables, follow [Download public metadata](download.md). The demo below only uses the bundled examples.

## Check the example data

```sh
python -m pilot demo ../pilot-small
```

Use a new output directory for each run. The program writes three snapshots and a `report.json` with the reconciled counts. A successful run prints the report and exits with status zero.

| Report entry | Expected result |
| --- | --- |
| `inventory_entries` | 580 named, 437 unknown, 251 mixed |
| `published_figure_counts` | 517,503 unknown, 589,437 research, 974,978 surveillance |
| `synthetic_fixture_rows` | 20 test records across four dataset labels |

The three tables have different units. See [data sources](sources.md) before interpreting the numbers.

## Exercise two versions at scale

```sh
python -m pilot demo ../pilot-large --scale
```

This runs the small checks again and generates two synthetic snapshots. The program verifies the number of records added, retained and removed. It also checks three kinds of metadata revisions. Inspect the saved results without recreating the files.

```sh
python -m pilot compare ../pilot-large/simulated-1 ../pilot-large/simulated-2
```

Expect 507,565 additions and zero removals. The [results page](results.md) explains the changes to the region field.

## Use an external hard drive

If the source or output lives on a USB drive, choose an existing directory on the laptop's internal disk for temporary files. The example below assumes your home directory is on the internal disk.

```sh
mkdir -p "$HOME/.cache/catalogue-pilot"
python -m pilot --scratch "$HOME/.cache/catalogue-pilot" demo ../pilot-usb --scale
```

The scratch directory and output destination are independent. For each import, allow local room for the source CSV, compressed output and any temporary DuckDB files. Comparison stages both compressed versions. The default scratch location follows Python's temporary directory settings. On some Linux installations this can be a RAM filesystem.

## Verify the installation

```sh
python -m unittest discover -s tests -v
```

The tests cover text preservation, record identity, revision counts, schema changes, overwrite protection and checksum failures.
