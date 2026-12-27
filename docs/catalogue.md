# One local catalogue for healthcare studies
Several studies can share a collection even when they disagree about which records to include. Keep the imported records together with their source and release, then save each study’s selection separately. This allows a reader to distinguish a change in the eligibility criteria from a change in the underlying collection. The following examples use the metadata pilot to illustrate this distinction.
## Recording biosynthetic regions
For AllTheBacteria (ATB), described by [Hunt et al. (2024)](#ref-hunt-2024), the pilot keeps one row per assembly in `records`. Five optional [tables](catalogue.md#adding-tables) accept existing identifiers and evidence. The importer supplies the keys below when it recognises the table name. Each input represents one source and release. The relationship checks have been tested on MITE citations. Their application to the original GECCO exports remains unverified.

| Table | Unique combination of columns | Evidence retained |
| --- | --- | --- |
| `region_status` | `record_id` | Processing outcome in the required `status` column, linked to an ATB assembly |
| `regions` | `record_id`, `region_id` | A reported region on a successfully processed assembly |
| `occurrences` | `record_id`, `locus_id` | One annotated locus on the original assembly |
| `region_loci` | `record_id`, `region_id`, `locus_id` | A reported link to a locus on the same assembly |
| `cluster_products` | `mibig_id`, `product_id`, `reference_id` | A publication supporting a curated association between a cluster and a product |

With both region tables present, `region_counts` reports `predicted_regions` for each ATB record. The view assigns zero only to records with `PASS` and no region in the supplied summaries. A failed or absent status gives a null count. A prediction for an assembly without a successful status stops publication. Supply the complete summaries for the processing run and give their expected `rows` in the plan. A digest and a matching count verify the supplied file. Establishing that it covers the whole run depends on the source documentation.

Give each prediction an identifier local to its source and release. Retain the original assembly, contig and coordinates, including the coordinate convention and any indication of incomplete boundaries. Store each reported association separately in `region_loci`. A locus can overlap more than one prediction, and the same region may have several classifications. Keep the original predictions even when a region cannot be matched to a Bakta locus.

For a study of family prevalence by hospital, count each eligible isolate once per family before linking the results to products or publications. Otherwise a well-studied cluster with several known products can give one isolate more weight than another with an equally informative genome.
## ATB releases are additive
A release may replace an earlier snapshot or add records to it. For the [ATB batches in the worked example](results.md#cumulative-atb-metadata), each increment adds assemblies. The Forde group’s metadata already combine the base and the first increment. Appending that increment separately would count the same contribution twice. It is possible to establish the coverage of a combined export even when the first release of an individual assembly is unknown.

An older sample can lose its species label when the criteria for assigning names change. Its assembly may still be present in the collection. Keeping a dated source for each taxonomic assertion lets us distinguish reclassification from a change in sampling. Similarly, if an annotation is missing or failed, an apparent absence of a gene remains unresolved.
## Local workflow
The Linux command `python -m pilot collect` imports local metadata and linked tables into Parquet and inventories existing PanMAN archives. It treats each archive as an opaque file. A registry entry documents who supplied it, its declared scope and the bytes we have. It makes no assertion that a particular assembly occurs in that file. The workflow does not build, decode or query a PanMAN.

For this stage the dependency is simple. Each metadata input produces an independent partition. The published catalogue lists the partitions that belong together. Python and DuckDB are sufficient, and the records of completed work live beside the outputs, so resuming a build is independent of a workflow engine’s run history.
### Reproduce the linked tables
After installing the pilot, run the following command in the repository root. The [study plan](https://github.com/leomrtns/microbial-catalogue/blob/main/pilot/expanded.toml) identifies each source and the SHA-256 digest of its input. The command fetches missing files from the cited GitHub revisions into `../atb-metadata` and `../pilot-expansion`, builds the catalogue twice to check reuse and writes a new report.

```sh
# Keep the reusable catalogue separate from the report for this run.
# Compare every saved value with the delimited source using a second reader.
python -m pilot.expanded ../linked-catalogue ../linked-report --download --audit
```

After the first download, omit `--download` to run offline. A subsequent report requires a new destination. Keep the catalogue directory to reuse the partitions. Omit `--audit` for routine use or set `--scratch` to an existing directory on the internal drive. The fixed study refuses to supersede a different set of ATB inputs. See the [linked metadata study](results.md#linked-metadata) for the expected outputs, the material that can be checked offline and the terms of reuse. The original [ATB workflow](catalogue.md#run-with-the-published-metadata) remains available separately.

To count the MIBiG accessions associated with each group of MITE entries, query the links directly. Joining every reference first would give more rows to associations with several citations. A left join retains entries whose source lists no link.

```python
from pilot.collection import open_collection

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

An accession may occur in both groups. To count distinct accessions overall, repeat the count on the combined rows rather than adding the subtotals.
### Adding tables
A `[[table]]` entry in a collection plan declares a unique `name`, a local `file`, its `source` and the expected `sha256`. Supply a `key` listing the columns that uniquely identify a row, except for the five [predefined tables](catalogue.md#recording-biosynthetic-regions). For each reference, `columns` must match the complete key of the parent `table` in order. The expanded plan uses the pair `mibig_id` and `mite_id` to identify the association supported by each citation. Either identifier alone would lose that specificity.

The importer reads CSV and TSV files, optionally compressed with gzip. It preserves fields as text and maps empty cells to null. For a headerless file, list every column in `columns` in source order. Use lowercase names beginning with a letter, followed by letters, digits or underscores. Set `rows` to check a published count. An empty table requires `rows = 0`. The importer rejects missing keys, repeated keys and unmatched references. Even after publication, the original files remain separate from the saved Parquet tables.

A restart verifies the digests of both input and saved files. Each published table retains its name and source. To retain multiple editions of a supplementary table, use distinct names with explicit keys. Keep a separate catalogue directory for changes to a predefined table. The corresponding source notes describe which outputs can be shared.
### Run with the published metadata
Follow the installation instructions for Python 3.11 or later and DuckDB. Run the following commands in the repository root with the virtual environment active. The supplied [TOML plan](https://github.com/leomrtns/microbial-catalogue/blob/main/pilot/atb.toml) expects the compressed table in `../atb-metadata`. This download contains the combined metadata only. The plan pins the SHA-256 digest of the 12,121,411-byte source.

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
python -m pilot collect pilot/atb.toml ../local-catalogue
python -m pilot collect pilot/atb.toml ../local-catalogue
```

Compare the first run’s record count with the source inventory. A new catalogue built from this file should report one partition built. The second should report `parts_built: 0`, `parts_reused: 1` and `published: false`. A first run with no registered PanMAN files is complete for this metadata source. Use `python -m pilot --scratch /path/to/local/scratch collect …` with an existing local directory if the destination is on USB. Allow space for two temporary uncompressed CSV copies, Parquet output and DuckDB spill files.
### Extend the plan
Paths resolve relative to the plan. Keep a personal copy outside Git and adjust its paths if you move it. Each `[[metadata]]` table describes one file with a `source` citation and the `releases` it covers. For separate inputs, give r0.2 and 2024-08 their own entries in chronological order. For a combined source use the supplied plan. Once a compatible May increment is available locally, append the following entry to the plan, replacing the path and citation with the details of that export.

```toml
# Include only the additional records in this file.
[[metadata]]
releases = ["2025-05"]
file = "may-increment.csv"
source = "Replace with the source and date of the local export"
```

A CSV follows the [snapshot schema](snapshots.md#input-format). A gzip-compressed TSV with suffix `.tsv.gz` may start with `genome` or `record_id`. The importer calls this column `record_id` and preserves the remaining values as text. Stable assembly identifiers must be unique across these partitions. Row numbers from a preview are unsuitable. The column `source_batch` is reserved for the scope of the input. The command checks the batch declarations and overlapping IDs. Completeness still depends on the source.

For an existing PanMAN with documented ATB provenance, the optional entry below illustrates the fields. Supply the actual label, file, source and release scope. The label identifies this particular file throughout its lifetime. The public PanMANs described by [Walia et al. (2026)](#ref-walia-2026) have their own provenance and should not be labelled as ATB archives on the basis of shared species.

```toml
# Register an existing local archive. A release label describes its source.
[[panman]]
label = "replace-with-local-archive-label"
file = "replace-with-local-path.panman"
source = "Replace with the archive citation or local provenance record"
releases = ["r0.2", "2024-08"]
```

Either type of entry can include `sha256` when a trusted digest is available. The program records an observed digest in all cases. Registering a file does not establish its licence or validate its internal format.
## Make a small study view
For the supplied ATB plan, the [Python interface](https://github.com/leomrtns/microbial-catalogue/blob/main/pilot/collection.py) opens two public DuckDB relations. Plans with supplementary tables also expose a view for each table. In `records`, columns absent from a partition appear as null. The `panman` relation contains one row per registered archive. Joining these tables by release alone would wrongly associate every record with every archive from that release.

The following example measures the completeness of country and year in the Forde export. It creates a temporary view for one question and leaves the published records intact. The literal `NA` means missing in this specific source. The importer preserves it because other sources may use different conventions.

```python
from pilot.collection import open_collection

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

The first count gives the number of eligible assemblies and the second gives the denominator. Their difference counts excluded assemblies once, even if both fields are missing. Compare these counts with the joint distribution in the study of ATB metadata.

To keep a small study extract on disk, the next example saves the original identifiers and the two attributes for a single year. It records the selection alongside the input manifest. Run it against a published catalogue while no new build is in progress. The new directory is deliberately created once so that a later study cannot overwrite it accidentally.

```python
from pathlib import Path
from shutil import copyfile
from pilot.collection import open_collection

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
Keep the whole output directory. The active `catalogue.json` refers to immutable snapshots under `parts/`. Run `collect` again with the same output directory after an interruption or a change to the plan.

| Event | Work performed |
| --- | --- |
| Unchanged metadata | Check the input and cached Parquet digests. Reuse the partition without parsing the source again. |
| New or corrected metadata | Import only unseen input bytes for the given format. Check for overlap and reject replacements that lose previously published IDs. |
| New PanMAN file | Record its digest and size. Leave the metadata partitions in place. |
| Unchanged PanMAN file | Reuse its digest if the path, device, inode, size and modification and status-change times agree. Use `collect PLAN OUTPUT --verify` to rehash every archive. |
| Interrupted import or conflicting IDs | The previous publication stays active. Finished partitions remain available to the next run. |

The default archive check saves reads on the USB drive. Use a full audit to detect changes that filesystem metadata might miss. If bytes change under a registered label, retain or restore the original and give the replacement its own label. The plan must retain previously published releases and registered labels. To accept a source that legitimately withdraws records, review the differences and use a fresh destination.

A checksum failure in a published partition means the local copy needs attention. Keep the source and manifest and rebuild in a fresh directory. Publication replaces the manifest atomically after validation. It cannot repair damaged files or recover missing external archives. For corrections to existing observations, compare complete snapshots before accepting a replacement source. Save the plan and published manifest alongside any study extract to identify exactly which inputs contributed.
## References
<a id="ref-hunt-2024"></a>Hunt et al. (2024). [AllTheBacteria, bacterial isolate genomes from public sequencing archives]. *bioRxiv, preprint*. [doi:10.1101/2024.03.08.584059](https://doi.org/10.1101/2024.03.08.584059)

<a id="ref-walia-2026"></a>Walia et al. (2026). [PanMAN and the representation of pangenomes by mutation-annotated networks]. *Nature Genetics*. [doi:10.1038/s41588-025-02478-7](https://doi.org/10.1038/s41588-025-02478-7)
