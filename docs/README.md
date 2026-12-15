# Microbial Catalogue
The [review of microbial databases](databases.md) compares sources for a catalogue that retains differences among bacterial isolates. It includes an assessment of [Logan](logan.md) and a count of records with a country and collection year in the Forde group’s [AllTheBacteria metadata](genomes.md).

The review distinguishes access without registration from permission to reuse and redistribute data. It compares [pangenome graphs and gene families](families.md), [environmental gene catalogues](metagenomes.md) and [gut collections across hosts](gut.md). Each chapter includes a commented Bash or Python example using published data or documentation and proposes analyses with guenomu, genefam-dist and other phylogenetic methods. Four charts are available offline. The original GTDB figures in the [genome chapter](genomes.md) load from the GTDB repository.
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
The pilot covers administrative metadata and provenance. It does not read Bakta JSON or FASTA archives, identify duplicate genomes, or generate a gene-family catalogue.
