# Microbial Catalogue
The [review of microbial databases](docs/databases.md) compares sources for a bacterial gene-family catalogue, including [AllTheBacteria and its derivatives](docs/genomes.md) and [Logan](docs/logan.md). It includes counts of country and collection year coverage from the Forde group’s ATB metadata.

The review distinguishes access without registration from permission to reuse and redistribute data. It compares [pangenome graphs and gene families](docs/families.md), [environmental gene catalogues](docs/metagenomes.md) and [gut collections across hosts](docs/gut.md). Each chapter includes a commented Bash or Python example using published data or documentation and proposes analyses with guenomu, genefam-dist and other phylogenetic methods.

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

The site includes the core theme, runtime, and search plugin from [Docsify 5.1.0](https://www.npmjs.com/package/docsify/v/5.1.0) under its [MIT licence](docs/vendor/docsify-5.1.0/LICENSE). Reading and searching the local guide works offline. For GitHub Pages, the site source is the `/docs` folder on `main`.
