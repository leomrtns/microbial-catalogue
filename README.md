# Microbial Catalogue
[Microbial Gene Catalogues](docs/README.md) brings together the [review of microbial databases](docs/databases.md), the [catalogue design](docs/design.md) and the [research decisions](docs/decisions.md). The [comparison of country coverage by year](docs/sampling.md) illustrates how a study’s selection criteria can change the interpretation of the same public records.

The [catalogue handover and workflow](docs/catalogue.md) describes one local collection for healthcare studies. The [expanded pilot](docs/catalogue.md#reproduce-the-linked-tables) stores ATB metadata, GTDB classifications and published MITE links to MIBiG in separate Parquet tables. It reuses completed partitions and records the provenance of existing PanMAN archives.

The [review of microbial databases](docs/databases.md) compares sources for a gene catalogue that preserves variation among bacterial isolates. It includes [country and year coverage in AllTheBacteria](docs/databases.md#country-and-collection-year-in-atb), the [storage requirements of Logan50](docs/logan.md) and a comparison of [pangenomes and gene families](docs/families.md).

Each database chapter includes a commented example and proposes analyses with guenomu, genefam-dist and other phylogenetic methods. The figures are included in the repository for offline reading.

The [linked metadata results](results/linked-metadata/) include 901,341 GTDB classifications and 357 published links between MITE and MIBiG. The [audit](docs/results.md#linked-metadata) compared 5,689,246 rows with their sources across six tables. The ATB catalogue still contains 2,440,377 assemblies. The quality subset, reference collection and citations overlap or count different things.

The [ATB pilot results](results/atb-202408/) include country and year coverage for 2,440,377 assemblies, the study selection and checksums for both Parquet outputs. See the [validation notes](docs/results.md#cumulative-atb-metadata) for the source and checks.

The current [Python pilot](pilot/) tracks how metadata changes between releases. It saves checked Parquet snapshots, reports missing values, and distinguishes corrections from records that appear or disappear. The [original research notes and three exploratory files](https://github.com/leomrtns/microbial-catalogue/tree/3d7f5ac2799dc3c049d873aa2aab9bcaaa97184f) remain available in the Git history.

[Download public metadata](docs/download.md) · [Run the pilot](docs/quickstart.md) · [Snapshot format and Python API](docs/snapshots.md) · [Validation status](docs/results.md) · [Data sources and licences](docs/sources.md)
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
The [Docsify guide](docs/README.md) covers metadata provenance and local scratch storage. Serve the site from the repository root with the following command, then open [the local guide](http://127.0.0.1:8000/) in your browser.

```sh
# Serve the documentation on this computer only.
python3 -m http.server 8000 --bind 127.0.0.1 --directory docs
```

The site includes the core theme, runtime, and search plugin from [Docsify 5.1.0](https://www.npmjs.com/package/docsify/v/5.1.0) under its [MIT licence](docs/vendor/docsify-5.1.0/LICENSE). Reading and searching the local guide works offline.

To publish the same files on GitHub Pages, select **Deploy from a branch** and choose the `/docs` folder on `main`. Once enabled, the [published handbook](https://leomrtns.github.io/microbial-catalogue/) uses the same navigation and local assets.
