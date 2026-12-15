# Microbial Catalogue

This repository explores a bacterial gene-family catalogue. The current [Python pilot](pilot/) tracks how metadata changes between releases. It saves checked Parquet snapshots, reports missing values, and distinguishes corrections from records that appear or disappear. The original [research notes](261214.instructions.md), notebook, and extraction script remain separate experiments.

[Download public metadata](docs/download.md) · [Run the pilot](docs/quickstart.md) · [Snapshot format and Python API](docs/snapshots.md) · [Results and limitations](docs/results.md) · [Data sources and licenses](docs/sources.md)

## Try the metadata demo

Run these commands from the repository root with Python 3.11 or newer.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r pilot/requirements.txt
python -m pilot demo ../pilot-small
```

The demo uses bundled public summary data, an inventory and a synthetic test fixture. For the optional scale test, run `python -m pilot demo ../pilot-large --scale` with a fresh destination. It generates 2,440,377 synthetic records in its larger snapshot. Neither demo needs external drives or ATB archives.

## Download real metadata locally

After installing the dependency above, run the [metadata script](pilot/download_metadata.py) on a machine with access to OSF. It fetches three historical ENA tables and keeps them outside the repository.

```sh
python pilot/download_metadata.py ../atb-metadata --preview
```

Share `metadata-summary.json` for field coverage and, after reviewing it, `metadata-preview.csv` for a small example of the actual values. See the [download guide](docs/download.md) for the file list, offline checks and limits on interpretation.

## Browse the documentation

The [Docsify guide](docs/README.md) includes the measured run and a guide to local scratch storage. Serve the site from the repository root with the following command, then open [the local guide](http://127.0.0.1:8000/) in your browser.

```sh
python3 -m http.server 8000 --bind 127.0.0.1 --directory docs
```

The site includes the core theme, runtime, and search plugin from [Docsify 5.1.0](https://www.npmjs.com/package/docsify/v/5.1.0) under its [MIT license](docs/vendor/docsify-5.1.0/LICENSE). Reading and searching the local guide works offline. For GitHub Pages, the site source is the `/docs` folder on `main`.
