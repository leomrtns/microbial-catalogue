# Microbial Catalogue
The [handbook](docs/README.md) opens with a review of microbial databases. The related software project investigates how to maintain one local collection for healthcare studies, comparative genomics and phylogenomics. A researcher should be able to derive several study collections without repeating large downloads. The [design](docs/design.md) explains how we would retain individual observations. The [decision record](docs/decisions.md) gives the alternatives and the evidence still needed.
## Where the implementation ends
The [metadata pilot](pilot/) uses Python 3.11 or later on Linux, DuckDB 1.5.6 and Parquet. The published linked study corresponds to [revision 0510cf0](https://github.com/leomrtns/microbial-catalogue/commit/0510cf0a4dabf3091c2d1af55b8f198f2cac7149). Its results describe administrative records and published associations. The proposed catalogue of gene sequences has yet to be built.

| Starting point | What it does |
| --- | --- |
| [Snapshots](pilot/catalogue.py) | Import a CSV with stable IDs into a new directory. Compare checked snapshots, separating changes of schema, membership and field values. |
| [Collection](pilot/collection.py) and [tables](pilot/tables.py) | Validate keyed partitions and references, publish a manifest atomically and query the saved tables. Inventory existing PanMAN files as opaque bytes. |
| [Study plan](pilot/expanded.toml), [MITE projection](pilot/mite.py) and [report](pilot/expanded.py) | Pin source editions, check reuse, run the [summary queries](pilot/sql/) and optionally compare each row with the delimited input. |
| [ENA downloader](pilot/download_metadata.py) | Handle historical metadata exports and previews. Preview IDs are local to the file. The original ENA transfers remain unverified. |

Use the [quick start](docs/quickstart.md) for installation and offline checks. The [collection workflow](docs/catalogue.md#local-workflow) distinguishes persistent output from scratch space. Reuse the catalogue directory and give each report a fresh destination. The offline tests use the open outputs. Repeating the complete source audit also requires inputs outside Git.
## Evidence to preserve
The [AllTheBacteria release table](docs/catalogue.md#atb-releases-are-additive) gives 1,932,812 assemblies in r0.2 and 507,565 additional assemblies in August 2024. The Forde group’s combined export already includes both. A further 322,920 in May 2025 bring the published total to 2,763,297. The pilot covers the first two batches only.

The [ATB results](results/atb-202408/) count 2,440,377 distinct assembly IDs. Country and year were both available for 1,381,588 assemblies. The source uses literal `NA`. Among the 102,575 assemblies dated 2020, 98,169 had a country. Retain the aggregate results and provenance. Redistribution terms for the individual exports remain unclear.

The [six-table audit](results/linked-metadata/audit.json) found no discrepancies across 5,689,246 rows. The [restart](results/linked-metadata/restart.json) reused one metadata partition and five supplementary tables. No new manifest was published. See the [validation notes](docs/results.md) and [licences](docs/sources.md#linked-tables) for the scope of these checks.

- The 2,346,079 high-quality records overlap the ATB collection. The remaining 94,298 remain available.
- The 901,341 GTDB R232 classifications use shortened assembly accessions. A verified mapping to ATB is still needed.
- MITE 1.33 contributed 563 entries, 357 links to 172 MIBiG accessions and 529 citation rows. These refer to MIBiG 4.0.1. The [review of MIBiG 5.0](docs/clusters.md#mibig-and-compound-activity) concerns a separate edition.

## Outstanding evidence
The project has Bakta archives for the first two batches. Their contents, the corresponding assembly inventory on local storage and the original GECCO summaries still need checking. The optional region tables accept existing identifiers. No observed genome-wide family counts, identity profiles or phylogenetic results follow from the metadata import.

Roughly 20,000 families is a working estimate. UniRef50 is one candidate classification. The catalogue should preserve every occurrence and the evidence for alternative assignments. Decisions about representative sampling belong to individual studies.

The intended computer is a Linux laptop with a 6 TB external USB hard disk. The working collection should leave space for sources, scratch files and study extracts. Sequence retrieval, PanMAN construction and access on this hardware remain unmeasured.
## Handbook
Part I is an independent review, from the [introduction](docs/introduction.md) to the [comparative assessment](docs/databases.md). Part II covers the proposed data model, [sequence storage](docs/storage.md) and [phylogenomic inference](docs/inference.md). The pilot, tests and reports belong to Part III. Part IV records the reasons to retain or reconsider the choices made so far.

The Docsify site lives in [docs](docs/) with the runtime, search plugin and figures stored locally. Serve it from the repository root as described in the [README](README.md#browse-the-documentation). The GitHub Pages source is `main` and `/docs`. Keep `.nojekyll` for the sidebar and change the search namespace in [index.html](docs/index.html) when revising indexed content.
