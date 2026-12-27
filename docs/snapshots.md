# Work with snapshots
Suppose you find a country in this year’s export that was missing from last year’s. Did someone add a sample from that country, or supply the location for a sample already in the collection? To tell the difference, compare the identifiers in the two exports. This works only if each identifier refers to the same record in both versions.

In this chapter we use the *metadata pilot*, our Python program for importing and comparing tables, to distinguish changes to existing records from additions and removals. You can [install the program](quickstart.md#install) and follow the examples with a table of your own.

A *snapshot* is a copy of a complete table as it stood at a particular time. Save each snapshot in a new directory. Some publishers distribute only the additions since the last release. For AllTheBacteria, for example, you need the original release and the subsequent additions. The next chapter explains how to combine them.
## Input format
Prepare a comma-separated file (CSV) in UTF-8 with a header and at least one data row. Name the first column `record_id` and include at least one metadata column. Give each column a different name. Start with a lower-case letter and use only lower-case letters, digits and underscores.

- Give each observation a distinct identifier. Keep any leading zeroes. The program reads identifiers as text, so `0001` and `1` are different identifiers.
- Leave no spaces or other whitespace at either end of an identifier. The program rejects the import if any identifier is missing or repeated within the file.
- The program reads the other fields as text too. It preserves partial dates and the literal string `NA`. An empty cell becomes a null value.
- If a cell is empty, check whether anyone assessed the biological attribute in question. You cannot conclude from a missing value that the attribute was absent.
## Save a version
From the repository root, with the pilot installed, supply the path to your CSV and a directory for the new snapshot. The example uses a preview of European Nucleotide Archive (ENA) metadata. If the output directory already exists, the program stops.

```sh
# Import the preview and save the table and its description together.
python -m experiments.metadata_pilot snapshot ../atb-metadata/metadata-preview.csv ../preview-v1
```

The program copies the source file to temporary storage and calculates a SHA-256 checksum as it reads the file. DuckDB ([Raasveldt and Mühleisen, 2019](#ref-raasveldt-2019)) writes a compressed table in Parquet format. The program then reads the table back to check the identifiers, count the rows and count empty cells in each field. Only after these checks succeed does it put the two files below in the new directory.

| File | Contents |
| --- | --- |
| `records.parquet` | The input rows as text columns with Zstandard compression |
| `manifest.json` | Version name, import time in UTC, source filename, SHA-256 digests, sizes in bytes, row count and missing counts by field |

In `manifest.json` the version name is the name of the output directory. Under `created_utc` you can find the date and time of import. Keep the original release date separately in your table or in your notes.
## Compare versions
Use this command with the directories of two complete snapshots, giving the earlier version first. If you created previews with the downloader, their identifiers refer to positions in each preview. You cannot use those identifiers to match observations across exports.

```sh
# Count differences between two saved tables using their shared identifier scheme.
python -m experiments.metadata_pilot compare ../earlier-version ../later-version
```

| Result | Interpretation |
| --- | --- |
| `added`, `removed`, `shared` | Record IDs only in the second version, only in the first, or present in both |
| `changed` | Two different nonempty values on a shared record |
| `filled` | An empty field gained a value |
| `lost` | A value became empty |
| `new_fields`, `dropped_fields` | A column appeared or disappeared from the schema |

Before comparing the tables, the program recalculates the checksum of each Parquet file and checks it against the corresponding manifest. It then matches records by identifier. The counts under `fields` apply only to columns and records present in both versions.

There is a third explanation for the appearance of a country in a later export. Someone may have corrected an earlier, nonempty value. Look under `added` for the number of new records. Under `fields`, find the entry for `country`. The count under `filled` is the number of previously empty cells that now contain a value. Under `changed` you can see how often someone replaced one nonempty value with another.

These are totals for all countries. To find out which records concern a particular country, inspect the two tables. You decide which value to use if the sources disagree.

If the second file contains only new records, every earlier record will appear to have been removed. Check how the publisher defines a release before interpreting the counts.
## Use Python
You can also import a file from Python. In the example below `source` is the path to an existing CSV. As on the command line, choose a directory that does not yet exist. The `snapshot` function returns the contents of `manifest.json` as a Python dictionary.

```python
from pathlib import Path
from experiments.metadata_pilot.catalogue import snapshot

# Locate the input CSV relative to the repository root.
source = Path("../atb-metadata/metadata-preview.csv")
# Write the snapshot and retain the summary returned by the pilot.
manifest = snapshot(source, Path("../preview-python"))
# Show the input digest, number of rows and counts of missing values.
print(manifest["source_sha256"], manifest["rows"], manifest["missing"])
```

If the checksum of a saved table differs from the one in the manifest, keep the affected version while you investigate. Check the original CSV against the source checksum in the manifest before you import it again in a new directory. Even a matching checksum cannot establish who supplied the original file.
## References
<a id="ref-raasveldt-2019"></a>Raasveldt and Mühleisen (2019). DuckDB: an embeddable analytical database. *Proceedings of SIGMOD, 1981–1984*. [doi:10.1145/3299869.3320212](https://doi.org/10.1145/3299869.3320212)
