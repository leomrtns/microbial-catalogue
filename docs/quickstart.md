# Run the pilot
In the [extract from the AllTheBacteria supplement](sources.md#date-and-quality-fields), the collection date is missing for records `0002` and `1127`. Open [`tests/data/dated_records.csv`](https://github.com/leomrtns/microbial-catalogue/blob/main/tests/data/dated_records.csv) and look at the `collection_date` column. For record `0002` the cell is empty. For record `1127` it contains the word `Missing`. If we counted only empty cells, we would overlook the second case.

In this exercise you’ll use the metadata pilot to save the table on your computer. You’ll then check which of the two entries the program counted as missing and whether you can still read the original values.

Why keep the whole table? Suppose you later want to compare dates by country. You can read the `country` column from the same file without downloading the data again.
## Metadata pilot
The pilot is a Python program for storing and comparing metadata. It uses DuckDB, a database that runs within the Python process ([Raasveldt and Mühleisen, 2019](#ref-raasveldt-2019)). When you import a table, the program writes the records to a compressed file in Parquet format. It saves that file and a description of the import together in a new directory. We call this a *snapshot*. Keep a separate snapshot for each version of the table.

The example file is already in the repository. Once you have installed the software, you can work offline with this extract or a few rows from an export of your own.
## Install
On Linux, use Python 3.11 or later. Open a terminal in the repository’s top directory. The first command creates a virtual environment in `.venv` so that you can install the pilot’s dependencies separately from the system copy of Python. Activate the environment in each new shell before running the pilot.

```sh
# Create an isolated Python environment and activate it in this shell.
python3 -m venv .venv
. .venv/bin/activate
# Install the packages required by the pilot in that environment.
python -m pip install -r pilot/requirements.txt
```
### Check the installation offline
The tests use published records and tables distributed with the repository. Run them with the virtual environment active. Then import the example file into a temporary directory and compare the snapshot with itself. None of these commands needs a network connection.

```sh
# Exercise the snapshot, collection, download and reporting code.
python -m unittest discover -s tests -v

# Save the example in a new directory and read it back for comparison.
checkdir="$(mktemp -d)"
python -m pilot snapshot tests/data/dated_records.csv "$checkdir/v1"
python -m pilot compare "$checkdir/v1" "$checkdir/v1"
```

Look for `OK` at the end of the tests. In the output of `snapshot`, `rows` is the number of records and `missing` gives the number of empty cells in each metadata column. The program counts the empty cell in record `0002` but retains `Missing` in record `1127` as text. You can inspect both entries in the saved file from the same shell.

```sh
# Inspect both entries in the saved table. Python displays an empty field as None.
python - "$checkdir/v1/records.parquet" <<'PYTHON'
import sys
import duckdb

records = duckdb.read_parquet(sys.argv[1])
print(records.filter("record_id IN ('0002', '1127')")
      .project("record_id, collection_date").order("record_id").fetchall())
PYTHON
```

You should see `[('0002', None), ('1127', 'Missing')]`. The program preserved the distinction between the two entries. For a study of collection dates you can count both as missing. To check how often a field was left blank, count only the first.

When you run `compare`, the program checks each `records.parquet` file against the description saved with it in `manifest.json`. It calculates a checksum, a number derived from the contents of the Parquet file using the SHA-256 algorithm. The program stops if this differs from the checksum recorded at import. It does not read the original CSV again. To check the accuracy of a reported date, you would need to consult the source of that observation.

Since you supplied the same snapshot twice, `shared` should equal `rows` and all the counts of differences should be zero. Here the identifiers are row numbers in the published extract. To compare independent exports you need identifiers that still refer to the same records if the rows change order.
## Choose a small input
Choose the input according to what you want to check. For instance, you can inspect how dates were written in a European Nucleotide Archive (ENA) table by reading a few rows.

| What you have | What you can check |
| --- | --- |
| A comma-separated file (CSV) with stable record identifiers | Count the empty cells in each column after import. |
| A preview from a downloaded ENA table | Check column formats and inspect the selected values. |
| Two versions of a table with the same ID scheme | Count changes, additions and removals. |

For a comparison between releases, supply your own CSV with a stable `record_id` column. The identifiers in an ENA preview refer to row positions in one file. A different record might occupy the same position in the next release.

If you follow the [public metadata guide](download.md), inspect `metadata-preview.csv` before importing it. The preview contains up to 50 rows from each selected table. To create it, you first download the complete tables.
### Save the snapshot
Run the following command if the preview is in `../atb-metadata`. Otherwise substitute the path to your CSV. Choose an output directory that does not yet exist.

```sh
# Import the preview and save the table and its description together.
python -m pilot snapshot ../atb-metadata/metadata-preview.csv ../preview-v1
```

The program prints the contents of `manifest.json`, the file that describes the import. Compare the filename, the SHA-256 checksum and the row count with those of the CSV you supplied. Check how many cells were empty in each column. If you used a preview, keep it with `metadata-summary.json`. The summary describes the full tables, so you will usually see more records there than in the preview.
### Trace a result
When you report a result, identify the [snapshot](snapshots.md) you used and keep a record of the rows and columns you selected. You can find the source filename, both file checksums, the counts and the time of import in the manifest. Record the source release and the date you retrieved it separately. You may have imported the file long after downloading it.
### Current scope
In the [study of linked metadata](catalogue.md#reproduce-the-linked-tables) we stored AllTheBacteria (ATB) assembly records and classifications from the Genome Taxonomy Database (GTDB) in separate Parquet tables. We also imported published links between entries in two databases. In MITE (Minimum Information about a Tailoring Enzyme) the curators describe enzymes. In MIBiG they describe biosynthetic gene clusters. Once you have installed DuckDB, you can follow the instructions for repeating that import. The [study directory](https://github.com/leomrtns/microbial-catalogue/tree/main/studies) lists the files, queries and offline checks. Each of the [empirical studies](results.md) has a subsection on how to reproduce it.

If you interrupt a large import, you can reuse the tables you have already saved. With the same software you can record the origin of an existing pangenome archive in PanMAN format. If you supply tables of gene occurrences and genomic regions, the program can check that their identifiers refer to records in the appropriate tables.

We plan to extend the pilot to read annotations directly from Bakta files. We could then investigate whether two assemblies have identical sequences for all copies of the gene families chosen for a study. We have yet to implement that comparison.
## Use an external hard drive
If you keep the source or the snapshot on a USB drive, you can put the temporary files on the laptop’s internal disk. In this example we assume that your home directory is on that disk. Create the directory before passing its name to `--scratch`.

```sh
# Create a directory for temporary files on the internal disk.
mkdir -p "$HOME/.cache/catalogue-pilot"
# Use local temporary storage while writing the snapshot to its own directory.
python -m pilot --scratch "$HOME/.cache/catalogue-pilot" snapshot ../atb-metadata/metadata-preview.csv ../preview-usb
```

The path after `--scratch` determines where the program puts temporary files. The last argument determines where it saves the snapshot. During import you need room on the temporary drive for a copy of the CSV, the compressed table and any temporary files DuckDB writes. During a comparison you need room for copies of both compressed tables. If you omit `--scratch`, Python selects the temporary directory. On some Linux systems the files there occupy RAM.
## References
<a id="ref-raasveldt-2019"></a>Raasveldt and Mühleisen (2019). DuckDB: an embeddable analytical database. *Proceedings of SIGMOD, 1981–1984*. [doi:10.1145/3299869.3320212](https://doi.org/10.1145/3299869.3320212)
