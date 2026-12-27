# One local catalogue for healthcare studies
For how many assemblies do we know the country of collection? For how many of those do we also know the year? You can answer both questions from the same table. If you keep only the rows you need for the second count, you can no longer recover the first.

For that reason we keep the records we import, together with their sources and releases, in a catalogue on disk. For each study we save a separate description of how we selected the records. If two researchers obtain different counts, they can then check whether they used different versions of the source or applied different selection criteria.

For this experiment we developed the [metadata pilot](quickstart.md#install), a Python program for importing and comparing tables. We use it here to link records across tables and save the selection for a particular study. The first section describes how we would record the results of an annotation. To try the software with public metadata, you can go straight to the [instructions for importing the published tables](catalogue.md#run-with-the-published-metadata).
## Recording biosynthetic regions
Suppose you have a list of predicted biosynthetic regions. An assembly is missing from the list. Did the researchers find no regions in that assembly, or did they encounter a problem when processing it? To tell the difference, you need a record of which assemblies they processed successfully.

For AllTheBacteria (ATB), described by [Hunt et al. (2024)](#ref-hunt-2024), we store one row per assembly in the table called `records`. You can supply processing results and identifiers of regions and genes in [additional tables](catalogue.md#adding-tables). Each table should describe a single source and release. For the five names below the importer already has rules for identifying a row and matching it to records in other tables. The columns that identify a row form its *key*.

We tested the software with citations from the Minimum Information about a Tailoring Enzyme (MITE) database. For each citation, we checked whether the pair of identifiers it referred to occurred in the corresponding table. We have yet to check the original exports of biosynthetic regions predicted with GECCO.

| Table | Unique combination of columns | Evidence retained |
| --- | --- | --- |
| `region_status` | `record_id` | Processing outcome in the required `status` column, linked to an ATB assembly |
| `regions` | `record_id`, `region_id` | A reported region on a successfully processed assembly |
| `occurrences` | `record_id`, `locus_id` | One annotated locus on the original assembly |
| `region_loci` | `record_id`, `region_id`, `locus_id` | A reported link to a locus on the same assembly |
| `cluster_products` | `mibig_id`, `product_id`, `reference_id` | A publication supporting a curated association between a cluster and a product |

When you supply `region_status` and `regions`, you can read the number of predictions per ATB assembly in the `predicted_regions` column of `region_counts`. For an assembly with status `PASS`, the count is zero if there is no corresponding row in `regions`. If processing failed or the status is unknown, the count is null. The importer rejects a prediction unless the corresponding assembly has status `PASS`.

For a zero to mean that no region was predicted, you need the complete list from that run. Give the expected number of rows in the `rows` field of the import plan for `regions`. The program compares the row count and checksum with the values you supply. Check the source documentation to find out whether the authors included all the predictions.

Use a distinct identifier for each prediction within a source and release. Record the assembly, the contig and the coordinates as reported. Keep the authors’ convention for numbering positions and any indication that a boundary was incomplete.

In `region_loci`, give each association between a region and a locus its own row. One locus may overlap several regions, and the authors may have assigned several classifications to the same region. Keep the prediction even if you cannot match it to a locus in the Bakta annotation.

Suppose you want to estimate the proportion of isolates at each hospital that carry a given gene family. Count each eligible isolate once for that family before looking up associated products or publications. If you count rows after combining all the tables, an isolate with a well-studied cluster may count several times simply because researchers have identified several products.
## ATB releases are additive
Before combining releases, find out whether the authors supplied a complete replacement or just the new records. In the [ATB example](results.md#cumulative-atb-metadata), the authors released additional assemblies in batches. The Forde group included both the original release and the first batch of additions in one export. If you append that batch to the export, you will count its assemblies twice.

We know which releases the combined file covers. Without a record of when each assembly first appeared, we cannot assign it to an individual batch.

A change to an existing record can also affect a comparison between years. For instance, taxonomists may revise the criteria for assigning a species name. An assembly may then appear without its earlier species name even though nobody removed the assembly. Keep the source and date of each classification so that you can distinguish a change in classification from a change in sampling. Likewise, if the annotation failed or is missing, you cannot infer that a gene was absent.
## Local workflow
On Linux, use `python -m experiments.metadata_pilot collect` to import local metadata files and any related tables. You specify the files and their sources in a text file called a *plan*. The program writes a separate compressed table in Parquet format for each input. We call each of these tables a *partition*. After checking the tables, the program writes their names and locations to `catalogue.json`. This file is the *manifest*. Consult it to see which partitions belong to the current version of the catalogue.

If you interrupt the import, you can run the same command again. The program stores the information needed to check each completed partition alongside the partition itself. You need only Python and DuckDB, the database software used by the pilot. You can resume the import without a separate workflow engine.

You can also register existing pangenome archives in PanMAN format. The program records the supplier and the releases you specify, together with the file size and checksum. It does not build or decode these archives. To find out whether a particular assembly occurs in one, you would need to examine the archive separately.
### Reproduce the linked tables
After installing the pilot, run the command below from the repository root. In the [study plan](https://github.com/leomrtns/microbial-catalogue/blob/main/experiments/linked-metadata.toml) we give a source and a SHA-256 checksum for each input. With `--download`, the program retrieves any missing files from the specified GitHub revisions and saves them in `../atb-metadata` and `../pilot-expansion`.

The program runs the import twice so that you can see which tables it reused on the second run. With `--audit`, it also reads each input independently and compares the values, in row order, with the saved table. For MITE this comparison starts with the tables of identifiers and citations extracted from the original files.

```sh
# Keep the reusable catalogue separate from the report for this run.
# Compare every saved value with the delimited source using a second reader.
python -m experiments.metadata_pilot.expanded ../linked-catalogue ../linked-report --download --audit
```

The first path names the catalogue. Keep using that directory if you want to reuse the same partitions. The second names the report directory. Choose a new one for each run. If the existing catalogue contains different ATB inputs, the program stops to avoid replacing them. In that case choose a new catalogue directory too.

Once you have all the inputs you can omit `--download` and work offline. Omit `--audit` if you do not need to compare every field again. To put temporary files on the internal drive, use `--scratch` with an existing directory on that drive. See the [study of linked metadata](results.md#linked-metadata) for the expected results, the checks you can repeat offline and the terms of reuse. For ATB alone, use the [original ATB instructions](catalogue.md#run-with-the-published-metadata).

For each status in MITE, how many enzyme entries are there? How many distinct accessions in MIBiG, a database of characterised biosynthetic gene clusters, did the MITE authors associate with those entries?

We start with the complete list of MITE entries and look up the corresponding pairs of identifiers. With a left join we keep the entry even if the authors listed no MIBiG accession for it. We have no need for the table of citations here. Including it would give us several rows for a pair supported by several publications.

```python
from experiments.metadata_pilot.collection import open_collection

# Open the saved Parquet tables without reading the downloaded files again.
with open_collection("../linked-catalogue") as db:
    # Count distinct identifiers on both sides of the relationship.
    print(db.execute("""
        SELECT status, count(DISTINCT e.mite_id) AS entries,
               count(DISTINCT l.mibig_id) AS linked_clusters
        FROM mite_entries e LEFT JOIN mibig_links l USING (mite_id)
        GROUP BY status ORDER BY status
    """).fetchall())
```

The first value in each row is the status, followed by the number of distinct MITE entries and the number of distinct MIBiG accessions. The same accession can occur in both groups. For the overall number of accessions, count distinct identifiers across all the rows. Adding the two subtotals would count some clusters twice.
### Adding tables
Add a `[[table]]` entry to the plan for each supplementary table. Give it a unique `name`, the path to the local `file`, a `source` and the expected SHA-256 checksum in `sha256`. In `key`, list the columns that together identify one row. You can omit `key` for the five [predefined tables](catalogue.md#recording-biosynthetic-regions).

To refer to a row in another table, specify the parent `table` and list the corresponding `columns` in the same order as the parent’s entire key. In the plan above, a citation refers to both a MIBiG cluster and a MITE entry. Either identifier on its own could refer to several different pairs.

You can supply comma-separated (CSV) or tab-separated (TSV) files, with or without gzip compression. The importer reads values as text and treats empty cells as null. If a file has no header, list the column names in source order in `columns`. Begin each name with a lower-case letter and use only lower-case letters, digits or underscores.

You can specify the expected row count in `rows`. For an empty table you must set `rows = 0`. The importer rejects missing or repeated keys and any reference for which it cannot find the parent row. It leaves the original files in place when it writes the Parquet tables.

On restart the program recalculates the checksums of the inputs and the saved tables. Each supplementary table keeps its original name and source. To keep several editions, give each a different name and state its key explicitly. If you change a predefined table, use a separate catalogue directory. Check the terms in the source notes before sharing the outputs.
### Run with the published metadata
If you only need the ATB metadata, install DuckDB under Python 3.11 or later, activate the virtual environment and run the commands below from the repository root. The [plan in TOML format](https://github.com/leomrtns/microbial-catalogue/blob/main/experiments/atb-202408.toml) specifies the path to the combined table in `../atb-metadata` and the SHA-256 checksum of the original 12,121,411-byte file. The download contains only the combined metadata.

```sh
# Keep the public table and all generated outputs outside the repository.
mkdir -p ../atb-metadata
table=../atb-metadata/atb202408_metadata.tsv.gz

# Fetch this revision once. Keep a failed transfer out of the input path.
if [ ! -e "$table" ]; then
  project=https://raw.githubusercontent.com/FordeGenomics/Metadata_AllTheBacteria
  revision=0776371a03c1765caaa49e430f58771c755a2732
  curl --fail --location --output "$table.part" \
    "$project/$revision/202408/output/atb202408_metadata.tsv.gz" &&
    mv "$table.part" "$table"
fi

# Run once to import, then repeat to check reuse of the same partition.
python -m experiments.metadata_pilot collect experiments/atb-202408.toml ../local-catalogue
python -m experiments.metadata_pilot collect experiments/atb-202408.toml ../local-catalogue
```

Compare the number of records in the first report with the source inventory. For a new catalogue, expect one new partition. You do not need any PanMAN files to complete this import. In the second report, look for `parts_built: 0`, `parts_reused: 1` and `published: false`. The program reused the existing partition and left the catalogue manifest unchanged.

If the destination is on a USB drive, you can put temporary files on the internal disk with `python -m experiments.metadata_pilot --scratch /path/to/local/scratch collect …`. Use a directory that already exists. Allow space for two uncompressed CSV copies, the Parquet output and any temporary files DuckDB writes when it runs short of memory.
### Extend the plan
The program interprets relative paths from the directory containing the plan. If you keep a personal copy outside Git, adjust the paths accordingly. Each `[[metadata]]` entry describes a single file. Cite its origin in `source` and list the batches it covers in `releases`.

For separate files, enter r0.2 and 2024-08 in chronological order. For a combined export use the supplied plan. If you obtain a compatible file containing only the May 2025 additions, append the entry below. Substitute the path and citation for your export.

```toml
# Include only the additional records in this file.
[[metadata]]
releases = ["2025-05"]
file = "may-increment.csv"
source = "Replace with the source and date of the local export"
```

A CSV must follow the [snapshot format](snapshots.md#input-format). In a gzip-compressed table with tabs between fields and the suffix `.tsv.gz`, you can use either `genome` or `record_id` for the first column. The importer names it `record_id` in the saved table and preserves the other values as text.

Use stable assembly identifiers. The row numbers in a preview apply only to that preview. Reserve the column name `source_batch` for the releases covered by the input. The program rejects overlapping identifiers across partitions and checks the order of the batches you list. You still need to check with the source that you have all the records for each batch.

If you have a PanMAN archive with documented ATB provenance, you can register it as in the example below. Replace the label, path, source and list of releases with those for your file. Use the same label for that file throughout its lifetime. [Walia et al. (2026)](#ref-walia-2026) describe public PanMAN archives from other sources. Finding the same species in one of these archives and in ATB would be insufficient reason to label the archive as an ATB collection.

```toml
# Register an existing local archive. A release label describes its source.
[[panman]]
label = "replace-with-local-archive-label"
file = "replace-with-local-path.panman"
source = "Replace with the archive citation or local provenance record"
releases = ["r0.2", "2024-08"]
```

For both `[[metadata]]` and `[[panman]]` you can include `sha256` if you have a checksum from a trusted source. The program records a checksum for each file in either case. You must check the licence separately. Registration involves no validation of the internal format of a PanMAN archive.
## Make a small study view
With the supplied ATB plan, you can use the [Python interface](https://github.com/leomrtns/microbial-catalogue/blob/main/experiments/metadata_pilot/collection.py) to query two tables in DuckDB. In `records` you can read the assembly metadata across all partitions. Where a column is absent from a partition you will see nulls in that column. The `panman` table lists one row per registered archive. If you join the two tables on release alone, you will associate every assembly with every archive from that release, regardless of which assemblies are actually in each archive.

For each supplementary table in the plan, you can also query a *view*, a named query that you can read as a table.

To find out how many assemblies in the Forde export have both a country and a collection year, we create a temporary view. In this export the authors used the text `NA` for missing values. The importer preserves that text because the convention varies from one source to another. We exclude `NA` and empty cells in this query and leave the original table unchanged.

```python
from experiments.metadata_pilot.collection import open_collection

# Read the published Parquet files without reopening the input archives.
with open_collection("../local-catalogue") as db:
    # Keep observations with both attributes for this question only.
    db.execute("""
        CREATE TEMP VIEW dated_with_country AS
        SELECT record_id, source_batch, country, year
        FROM records
        WHERE country IS NOT NULL AND country <> 'NA'
          AND year IS NOT NULL AND year <> 'NA'
    """)
    # Count the eligible records and retain the denominator for comparison.
    print(db.execute("SELECT count(*) FROM dated_with_country").fetchone()[0])
    print(db.execute("SELECT count(*) FROM records").fetchone()[0])

    # Inspect storage separately. An empty result means no registered files.
    print(db.execute("SELECT label, releases, bytes FROM panman").fetchall())
```

The first number is the count of assemblies with both fields recorded. The second is the total number of assemblies. Subtract the first from the second to count each excluded assembly once, even if both fields are missing. You can compare these counts with the table of country and year in the ATB study. The final line lists the registered archives. If you registered none, you should see `[]`.

To keep the records from 2020 with a reported country, run the next example when nobody is updating the catalogue. Alongside the selected rows, save the query you used and a copy of the catalogue manifest. You can then identify the source of each record and see why you included it. The command `study.mkdir()` fails if that directory already exists, so you cannot accidentally replace an earlier extract.

```python
from pathlib import Path
from shutil import copyfile
from experiments.metadata_pilot.collection import open_collection

# Use a new destination for this particular selection.
root = Path("../local-catalogue")
study = Path("../country-year-2020")
study.mkdir()

# Retain the selection and input provenance with the extract.
query = """
    SELECT record_id, source_batch, country, year FROM records
    WHERE year = '2020' AND country IS NOT NULL AND country <> 'NA'
"""
with open_collection(root) as db:
    db.sql(query).write_parquet(str(study / "records.parquet"), compression="zstd")
    (study / "selection.sql").write_text(query, encoding="utf-8")
    copyfile(root / "catalogue.json", study / "parent.json")
```
### Resume and audit
Keep the entire catalogue directory. In `catalogue.json` you can find the names of the partitions in use. Their contents stay unchanged under `parts/`. After an interruption or a change to the plan, run `collect` again with the same catalogue directory.

| Event | Work performed |
| --- | --- |
| Unchanged metadata | The program checks the input and Parquet checksums and reuses the partition without parsing the source again. |
| New or corrected metadata | The program imports files whose contents or format are new to the catalogue. It rejects overlapping IDs and any replacement that would remove existing IDs. |
| New PanMAN file | The program records the checksum and size of the archive. No metadata need importing again. |
| Unchanged PanMAN file | The program reuses the checksum if the path, device, inode, size and times of modification and status change all agree. |
| Interrupted import or conflicting IDs | You can still use the previous version of the catalogue. On the next run you can reuse any completed partitions. |

By default the program avoids reading large archives from the USB drive again when their file attributes are unchanged. To detect changes that those attributes might conceal, use `collect PLAN OUTPUT --verify`. The program will read each archive and calculate its checksum again. If the contents have changed under a registered label, retain or restore the original and give the replacement a new label.

When updating the plan, retain all previously included releases, supplementary tables and registered labels. If a supplier has withdrawn records, review the differences and import the new version in a fresh directory.

If the checksum of a saved partition differs from the recorded value, preserve the source files and manifest. Rebuild the catalogue in a fresh directory. After validation, the program replaces the old manifest with the new one in a single operation. This protects the old manifest during an interrupted import. It cannot restore damaged files or missing external archives.

If the supplier corrects existing observations, compare complete snapshots before accepting the replacement. Save the plan and the corresponding manifest with each study extract so that you know exactly which inputs you used.
## References
<a id="ref-hunt-2024"></a>Hunt et al. (2024). [AllTheBacteria, bacterial isolate genomes from public sequencing archives]. *bioRxiv, preprint*. [doi:10.1101/2024.03.08.584059](https://doi.org/10.1101/2024.03.08.584059)

<a id="ref-walia-2026"></a>Walia et al. (2026). [PanMAN and the representation of pangenomes by mutation-annotated networks]. *Nature Genetics*. [doi:10.1038/s41588-025-02478-7](https://doi.org/10.1038/s41588-025-02478-7)
