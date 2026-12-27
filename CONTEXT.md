# Microbial Catalogue
The [handbook](docs/README.md) begins with a review of microbial databases. The aim of the software project is to keep one local collection for healthcare studies, comparative genomics and phylogenomics. Researchers could then select the records for each study without repeating large downloads. In the [design chapter](docs/design.md) we explain which observations we would retain. In [Research decisions](docs/decisions.md) we discuss the alternatives and the evidence we still need.
## Where the implementation ends
For the [metadata pilot](pilot/) use Python 3.11 or later on Linux, DuckDB 1.5.6 and Parquet. We published the study of linked metadata at [revision 0510cf0](https://github.com/leomrtns/microbial-catalogue/commit/0510cf0a4dabf3091c2d1af55b8f198f2cac7149). We examined administrative records and published associations. We have yet to build the proposed catalogue of gene sequences.

| Starting point | What it does |
| --- | --- |
| [Snapshots](pilot/catalogue.py) | Import a CSV with stable identifiers into a new directory. Check each saved table against its checksum before comparing versions. Count changes to columns, records and individual values separately. |
| [Collection](pilot/collection.py) and [tables](pilot/tables.py) | Check the keys in each table and the links between tables. Replace the catalogue manifest in a single operation after validation. Query the saved tables. Record the source and checksum of a PanMAN archive without decoding it. |
| [Study plan](pilot/expanded.toml), [MITE records](pilot/mite.py) and [report](pilot/expanded.py) | Specify the source versions, check which tables the program reused and run the [summary queries](pilot/sql/). Optionally compare every row with the corresponding input file. |
| [ENA downloader](pilot/download_metadata.py) | Read historical exports from the European Nucleotide Archive. Identify rows within each preview by position. We have yet to verify a complete download from OSF. |

For installation and offline checks, see [Run the pilot](docs/quickstart.md). In the [collection workflow](docs/catalogue.md#local-workflow) we keep temporary files separate from the tables we intend to reuse. Keep the catalogue directory and write each report to a fresh destination. We can test the shared outputs offline. To compare every value with the original source we need files outside Git.
## Evidence to preserve
Use the [study index](studies/README.md) to locate the exact inputs, archived outputs, queries and reproduction instructions. The [ATB release table](docs/results.md#release-membership) distinguishes increments from the Forde group’s combined export. The [sampling study](docs/results.md#cumulative-atb-metadata) treats literal `NA` as missing. The individual exports have unclear redistribution terms. Keep their aggregates and provenance.

The [linked study](docs/results.md#linked-metadata) documents the audit, restart, quality subset, MultiTax projection and MITE cross-references. The [MIBiG review](docs/clusters.md#mibig-and-compound-activity) concerns a separate edition from the one cited by MITE. Preserve the identifier and version distinctions. The [inventory examples](docs/inventories.md) use separate pinned text files, cached under the ignored `local/` directory.
## Outstanding evidence
We have Bakta archives for the first two batches. We still need to check their contents, the inventory of assemblies on local storage and the original GECCO summaries. The optional region tables accept identifiers that researchers supply separately. We have yet to count families across genomes, compare profiles or infer phylogenies for the collection.

In the [decision record](docs/decisions.md#classification-and-copy-number) we explain the number of families assumed for planning and why we are considering UniRef50 for classifying proteins. Keep every occurrence and the evidence for alternative assignments. Choose representatives separately for each study.

We intend to use a Linux laptop with a 6 TB external USB hard disk. We need room for the working collection, the original files, temporary files and study extracts. We have yet to measure the time needed to retrieve sequences or build and read PanMAN archives on this hardware.
## Handbook
The [resource review](docs/introduction.md) and [comparative genomics chapters](docs/families.md) are independent of the software. The [research chapter](docs/research.md) connects published work on gene copies and species trees to prospective comparisons. Part III covers the design and pilot. Keep changing study results in Part IV. The appendices cover sources and research decisions.

The Docsify site lives in [docs](docs/) with the runtime, Prism grammars, search plugin and figures stored locally. Regenerate citations from [references.bib](references.bib) with `python tools/references.py`. Run `python tools/references.py --check` and `python studies/check.py`. Serve the site as described in the [README](README.md#browse-the-documentation). The GitHub Pages source is `main` and `/docs`. Keep `.nojekyll` for the sidebar and change the search namespace in [index.html](docs/index.html) when revising indexed content.
