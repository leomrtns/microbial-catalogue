# Microbial Gene Catalogues
*Genomic resources, comparative genomics and phylogenomic applications*

Public collections now contain millions of microbial genomes. For some species we have a single assembly. For others we have thousands from closely related isolates. The choice of a collection can therefore influence what we infer about the distribution and evolutionary history of a gene.

1. [Microbial databases](databases.md) Compare the coverage of isolate collections, environmental samples and host microbiomes.
2. [Catalogue design](design.md) Trace a gene from a sample to a family, retaining the evidence for each assignment.
3. [Software and results](quickstart.md) Run the metadata pilot and examine the published comparisons with the source records.
4. [Research decisions](decisions.md) Follow the reasoning behind the choices of sampling, storage and representation.
## The database review
The [review of microbial databases](databases.md) compares sources for a gene catalogue that preserves variation among bacterial isolates. It includes [country and year coverage in AllTheBacteria](databases.md#country-and-collection-year-in-atb), the [storage requirements of Logan50](logan.md) and a comparison of [pangenomes and gene families](families.md).

The distinction between a [gene family and a biosynthetic cluster](families.md#biosynthetic-gene-clusters) matters when interpreting [experimental evidence](specialist.md#mibig-and-compound-activity). For studies of geographical distribution, even the [requirement for a recorded country](sampling.md) can change which collection year appears better represented.

Each database chapter includes a commented example and proposes analyses with guenomu, genefam-dist and other phylogenetic methods. The figures are included in the repository for offline reading.
## Microbial Catalogue
The [catalogue handover and workflow](catalogue.md) describes one local collection for healthcare studies. The [expanded pilot](catalogue.md#reproduce-the-linked-tables) stores AllTheBacteria (ATB) metadata, Genome Taxonomy Database (GTDB) classifications and published [links between MITE enzyme entries and MIBiG clusters](specialist.md#mite-cross-references) in separate Parquet tables. It reuses completed partitions and records the provenance of existing [PanMAN archives](catalogue.md#where-panman-fits).
## Metadata pilot
Use a small set of actual metadata records to check that an import preserves the original values, missing fields and provenance. Keep each version as a separate Parquet snapshot.

[Run the pilot](quickstart.md) · [Download public metadata](download.md) · [Validation status](results.md)
### Choose the input
A preview of a European Nucleotide Archive (ENA) table is useful for inspecting its format before a larger import.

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
