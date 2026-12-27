# Microbial Catalogue
[Microbial Gene Catalogues](https://leomrtns.github.io/microbial-catalogue/) is a handbook of genomic resources, comparative genomics and phylogenomic applications. The [review of microbial databases](docs/introduction.md) can be read independently of the software.

The [comparative genomics chapters](docs/families.md) consider how gene families, pangenomes and phylogenies represent variation among isolates. [Which copy represents a lineage?](docs/research.md) connects the choice of a ribosomal marker to research questions for guenomu, genefam-dist, Obuina and Curupixá.

The [catalogue design](docs/design.md) and [research decisions](docs/decisions.md) explain why we want one local collection from which to select records for individual healthcare studies. The [expanded pilot](docs/catalogue.md#reproduce-the-linked-tables) stores assembly metadata, genome classifications and published associations in separate Parquet tables. It reuses completed partitions and records the provenance of existing PanMAN archives.
## Published results
The [study index](studies/README.md) identifies the scripts, data, checksums and limitations of each comparison. The [inventory examples](docs/inventories.md) include the cost of retaining Logan50 membership records. The [AllTheBacteria study](docs/results.md#cumulative-atb-metadata) examines how requiring a recorded country changes a comparison between collection years. The [linked study](docs/results.md#linked-metadata) explains why classifications, quality subsets and citations have different denominators.

The [ATB outputs](results/atb-202408/) include coverage summaries, the study selection and checksums for both Parquet outputs. The [linked outputs](results/linked-metadata/) include the open GTDB and MITE tables, source audit and restart records. Run `python studies/check.py` after installation to check the archived evidence offline. The full source comparison requires external inputs.
## Software
The current [Python pilot](pilot/) tracks how metadata changes between releases. It saves checked Parquet snapshots, reports missing values, and distinguishes corrections from records that appear or disappear. The [original research notes and three exploratory files](https://github.com/leomrtns/microbial-catalogue/tree/3d7f5ac2799dc3c049d873aa2aab9bcaaa97184f) remain available in the Git history.

[Download public metadata](docs/download.md) · [Run the pilot](docs/quickstart.md) · [Work with snapshots](docs/snapshots.md) · [Empirical studies](docs/results.md) · [Data sources](docs/sources.md)

See the [input format](docs/snapshots.md#input-format) and [Python API](docs/snapshots.md#use-python) for snapshots and the [upstream licences](docs/sources.md#upstream-licences) for data reuse.
## Run a small metadata pilot
Use Python 3.11 or newer. Start from the repository root with a small CSV from your own records or a reviewed preview from the [metadata downloader](docs/download.md).

```sh
# Create an isolated Python environment and activate it in this shell.
python3 -m venv .venv
. .venv/bin/activate
# Install the packages required by the pilot in that environment.
python -m pip install -r pilot/requirements.txt
# Save the existing preview as a checked Parquet table in a new directory.
python -m pilot snapshot ../atb-metadata/metadata-preview.csv ../preview-v1
```

The last command expects an existing preview CSV and a new destination directory. Substitute your input path if needed. The [quick start](docs/quickstart.md) explains the required columns, provenance checks and limits of a preview. The software stops if the input is missing.
## Browse the documentation
The [handbook](docs/README.md) includes the figures for offline reading and covers metadata provenance and local scratch storage. Serve the site from the repository root with the following command, then open [the local guide](http://127.0.0.1:8000/) in your browser.

```sh
# Serve the documentation on this computer only.
python3 -m http.server 8000 --bind 127.0.0.1 --directory docs
```

The site includes the core theme, runtime, and search plugin from [Docsify 5.1.0](https://www.npmjs.com/package/docsify/v/5.1.0) under its [MIT licence](docs/vendor/docsify-5.1.0/LICENSE). The [Prism 1.30.0 components](docs/vendor/prismjs-1.30.0/LICENSE) provide syntax highlighting. Reading, searching and highlighting work offline.

Edit [references.bib](references.bib) to update a publication. Use `python tools/references.py` to rebuild all chapter lists and `python tools/references.py --check` to check for stale entries. Square brackets indicate a short description of a work where the exact title has yet to be verified.

GitHub Pages publishes this directory using **Deploy from a branch** with `main` and `/docs` selected. The published handbook uses the same navigation and local assets.
