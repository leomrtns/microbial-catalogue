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
Use the [study index](studies/README.md) to locate the exact inputs, archived outputs, queries and reproduction instructions. The [ATB release table](docs/results.md#release-membership) distinguishes increments from the Forde group’s combined export. The [sampling study](docs/results.md#cumulative-atb-metadata) treats literal `NA` as missing. The individual exports have unclear redistribution terms. Keep their aggregates and provenance.

The [linked study](docs/results.md#linked-metadata) documents the audit, restart, quality subset, MultiTax projection and MITE cross-references. The [MIBiG review](docs/clusters.md#mibig-and-compound-activity) concerns a separate edition from the one cited by MITE. Preserve the identifier and version distinctions. The [inventory examples](docs/inventories.md) use separate pinned text files, cached under the ignored `local/` directory.
## Outstanding evidence
The project has Bakta archives for the first two batches. Their contents, the corresponding assembly inventory on local storage and the original GECCO summaries still need checking. The optional region tables accept existing identifiers. No observed genome-wide family counts, identity profiles or phylogenetic results follow from the metadata import.

The [decision record](docs/decisions.md#classification-and-copy-number) explains the working estimate and the choice of UniRef50 as a candidate classification. The catalogue should preserve every occurrence and the evidence for alternative assignments. Decisions about representative sampling belong to individual studies.

The intended computer is a Linux laptop with a 6 TB external USB hard disk. The working collection should leave space for sources, scratch files and study extracts. Sequence retrieval, PanMAN construction and access on this hardware remain unmeasured.
## Handbook
The [resource review](docs/introduction.md) and [comparative genomics chapters](docs/families.md) are independent of the software. The [research chapter](docs/research.md) connects published work on gene copies and species trees to prospective comparisons. Part III covers the design and pilot. Keep changing study results in Part IV. The appendices cover sources and research decisions.

The Docsify site lives in [docs](docs/) with the runtime, Prism grammars, search plugin and figures stored locally. Regenerate citations from [references.bib](references.bib) with `python tools/references.py`. Run `python tools/references.py --check` and `python studies/check.py`. Serve the site as described in the [README](README.md#browse-the-documentation). The GitHub Pages source is `main` and `/docs`. Keep `.nojekyll` for the sidebar and change the search namespace in [index.html](docs/index.html) when revising indexed content.
