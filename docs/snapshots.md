# Work with snapshots
If a location first appears in a later export, was a new sample added or was an existing sample described more fully? To tell the difference we need a consistent record identifier across exports. A snapshot preserves the complete state of one table at a particular time. Save each version in a new directory. For the AllTheBacteria base and its additive releases use the cumulative workflow described in the next chapter.
## Input format
Use a UTF-8 CSV with a header. Start with `record_id`, followed by at least one metadata column. Column names start with a lowercase letter and contain only lowercase letters, digits and underscores.

- Each ID must be unique within the file, nonempty and free of surrounding whitespace. Leading zeroes matter.
- All values are read as text. Empty fields become null. Literal `NA` and partial dates stay as written.
- Keep distinct observations under distinct IDs. A repeated ID within one version fails validation before the snapshot is published.
- A missing field value does not establish a biological absence.
## Save a version
```sh
# Save the existing preview as a checked Parquet table in a new directory.
python -m pilot snapshot ../atb-metadata/metadata-preview.csv ../preview-v1
```

The command copies the input to scratch space in a single pass while computing its SHA-256 digest. DuckDB ([Raasveldt and Mühleisen, 2019](#ref-raasveldt-2019)) writes and validates the Parquet table locally. The program then publishes two files together in a new directory.

| File | Contents |
| --- | --- |
| `records.parquet` | The input rows as text columns with Zstandard compression |
| `manifest.json` | Version name, import time in UTC, source filename, SHA-256 digests, sizes in bytes, row count and missing counts by field |

The version name is the output directory name. The timestamp records the import time. The source release date is separate information and should be preserved in your table or accompanying notes.
## Compare versions
Only compare independent exports if the same IDs refer to the same observations. Replace these directory names with your two snapshot paths. The downloader's preview IDs are local to the preview and cannot be used to match records.

```sh
# Count differences between two saved tables using their shared identifier scheme.
python -m pilot compare ../earlier-version ../later-version
```

| Result | Interpretation |
| --- | --- |
| `added`, `removed`, `shared` | Record IDs only in the second version, only in the first, or present in both |
| `changed` | Two different nonempty values on a shared record |
| `filled` | An empty field gained a value |
| `lost` | A value became empty |
| `new_fields`, `dropped_fields` | A column appeared or disappeared from the schema |

The comparison verifies the Parquet checksums before reading the data. It reports field changes only for shared IDs and shared columns. It never picks a preferred value. Comparing a full file with a file containing only additions will make earlier records appear removed.
## Use Python
Use an existing input file and a fresh output directory. The variable `source` gives the path to the CSV. The second argument to `snapshot` names the new directory. The function returns a dictionary, `manifest`, which describes exactly the rows read from the file.

```python
from pathlib import Path
from pilot.catalogue import snapshot

# Locate the input CSV relative to the repository root.
source = Path("../atb-metadata/metadata-preview.csv")
# Write the snapshot and retain the summary returned by the pilot.
manifest = snapshot(source, Path("../preview-python"))
# Show the input digest, number of rows and counts of missing values.
print(manifest["source_sha256"], manifest["rows"], manifest["missing"])
```

If a checksum fails, check the original CSV and the manifest. Preserve the affected version and reimport the original file to a new directory. A checksum detects changes relative to the manifest. It does not authenticate the publisher.
## References
<a id="ref-raasveldt-2019"></a>Raasveldt and Mühleisen (2019). DuckDB: an embeddable analytical database. *Proceedings of SIGMOD, 1981–1984*. [doi:10.1145/3299869.3320212](https://doi.org/10.1145/3299869.3320212)
