# Microbial Catalogue
The [catalogue handover and workflow](catalogue.md) describes one local collection for healthcare studies. The [expanded pilot](catalogue.md#reproduce-the-linked-tables) stores ATB metadata, GTDB classifications and published MITE links to MIBiG in separate Parquet tables. It reuses completed partitions and records the provenance of existing PanMAN archives.

The [review of microbial databases](databases.md) compares sources for a gene catalogue that preserves variation among bacterial isolates. It includes [country and year coverage in AllTheBacteria](databases.md#country-and-collection-year-in-atb), the [storage requirements of Logan50](logan.md) and a comparison of [pangenomes and gene families](families.md).

Each chapter includes a commented example and proposes analyses with guenomu, genefam-dist and other phylogenetic methods. The figures are included in the repository for offline reading.
## Metadata pilot
Use a small set of actual metadata records to check that an import preserves the original values, missing fields and provenance. Keep each version as a separate Parquet snapshot.

[Run the pilot](quickstart.md) · [Download public metadata](download.md) · [Validation status](results.md)
### Choose the input
| What you have | What you can check |
| --- | --- |
| A CSV with stable record IDs | Import the table and inspect field coverage. |
| A preview from a downloaded ENA table | Check column formats and inspect the selected values. |
| Two versions of a table with the same ID scheme | Count changes, additions and removals. |

Preview IDs describe row positions in a file. They cannot establish whether two releases contain the same observation.
### Trace a result
Each [snapshot](snapshots.md) includes a JSON manifest with the source filename, import time, checksums and counts. Keep the source details with the snapshot. The [source guide](sources.md) explains the difference between release dates and metadata retrieval dates.
### Current scope
The [results](results.md#linked-metadata) cover public metadata and cross-references. The pilot can validate tables of occurrence and region identifiers supplied separately. Reading Bakta annotations and establishing identity across the chosen gene families remain future work.
