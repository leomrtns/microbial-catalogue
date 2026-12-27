# Microbial Catalogue
If two laboratories report the same gene sequence, should we count it once or twice? In [*Microbial Gene Catalogues*](https://leomrtns.github.io/microbial-catalogue/) we explore how the answer depends on the question we are asking and on what each laboratory sampled.
## Where to start
| I want to… | Directory | What I’ll find there |
| --- | --- | --- |
| Read the textbook | [docs](docs/) | Chapters, figures and the site you can read offline |
| Repeat a calculation | [experiments](experiments/) | A guide to each study, its data, queries and software |
| Edit the bibliography or check the book | [book-tools](book-tools/) | Bibliography, reference generator and navigation tests |

Parts I–III of the book cover [microbial genomic resources](docs/introduction.md), [comparative microbial genomics](docs/families.md) and [catalogue design](docs/design.md). You can read all three without installing software. In [Which copy represents a lineage?](docs/research.md) we ask whether the choice of a ribosomal gene copy affects the relationships we infer between species. We propose ways to investigate the question with guenomu, genefam-dist, Obuina and Curupixá.

In [Part IV](docs/quickstart.md) we describe our experiments with public metadata. We want to find out how researchers could use one local collection for several healthcare studies. In [Research decisions](docs/decisions.md) we discuss the alternatives.
## Published results
Use the [study index](experiments/README.md) to find the scripts, input files, checksums and limitations of each comparison. In the [inventory examples](docs/inventories.md) we calculate how much space it takes to store the list of members of each Logan50 cluster. In the [AllTheBacteria study](docs/results.md#cumulative-atb-metadata) we examine how the number of assemblies we count for each year changes when we require a country of collection. In the [study of linked records](docs/results.md#linked-metadata) we distinguish counts of assemblies from counts of classifications, associations and citations.

For [AllTheBacteria (ATB)](experiments/atb-202408/) we include summaries of the available dates and locations, the query we used to select records and the checksums of both Parquet files. In the [second report](experiments/linked-metadata/) you can find the tables we can redistribute from the Genome Taxonomy Database (GTDB) and the MITE enzyme database. We also include the results of comparing the tables with the inputs and repeating the import.

After installation, run `python experiments/check.py` to check the archived results offline. To compare every value with the original, you will also need the external inputs listed in the study index.
## Software
We developed a [Python program](experiments/metadata_pilot/) to import and compare microbial metadata. We call it the *metadata pilot*. You can save a version of a metadata table as a Parquet file and count empty cells in each column. When you compare two versions, the program checks the saved files against their checksums. It reports changes to existing records separately from additions and removals.

For the [linked study](docs/catalogue.md#reproduce-the-linked-tables) we saved assembly descriptions, genome classifications and published associations in separate Parquet tables. If an import stops, you can reuse the tables you have already saved. You can also record the source of a pangenome archive in PanMAN format without copying its contents.

The [original research notes and three exploratory files](https://github.com/leomrtns/microbial-catalogue/tree/3d7f5ac2799dc3c049d873aa2aab9bcaaa97184f) remain available in the Git history.

[Run the pilot](docs/quickstart.md) · [Download public metadata](docs/download.md) · [Work with snapshots](docs/snapshots.md) · [Empirical studies](docs/results.md) · [Data sources](docs/sources.md)

For snapshots, see the [input format](docs/snapshots.md#input-format) and [Python API](docs/snapshots.md#use-python). Before sharing data, check the [upstream licences](docs/sources.md#upstream-licences).
### Run a small metadata pilot
On Linux, use Python 3.11 or later. Run these commands in the repository root. The example uses a small table supplied with the repository, so you can try the import without downloading metadata.

```sh
# Create an isolated Python environment and activate it in this shell.
python3 -m venv .venv
. .venv/bin/activate
# Install the packages required by the pilot in that environment.
python -m pip install -r experiments/metadata_pilot/requirements.txt
# Save the published extract in a new directory.
python -m experiments.metadata_pilot snapshot experiments/example-data/dated_records.csv ../preview-v1
```

To repeat the example with your own CSV, replace `experiments/example-data/dated_records.csv` with the path to your file. You can also use `../atb-metadata/metadata-preview.csv` after creating and inspecting a preview with the [metadata downloader](docs/download.md). Choose a new destination directory each time. The program stops if the input is missing or the directory already exists. The [quick start](docs/quickstart.md) explains which columns you need and how to interpret the counts.
## Browse the documentation
You can read the [book](docs/README.md) and view the figures offline. The practical chapters explain how to record the origin of your data and where to put temporary files. Run this command from the repository root, then open [the local guide](http://127.0.0.1:8000/) in your browser.

```sh
# Serve the documentation on this computer only.
python3 -m http.server 8000 --bind 127.0.0.1 --directory docs
```

We include the core theme, runtime and search plugin from [Docsify 5.1.0](https://www.npmjs.com/package/docsify/v/5.1.0) under its [MIT licence](docs/vendor/docsify-5.1.0/LICENSE). We use [Prism 1.30.0](docs/vendor/prismjs-1.30.0/LICENSE) to colour the code examples. You can search the book and read the highlighted examples offline.

To correct or add a bibliographic entry, edit [book-tools/references.bib](book-tools/references.bib). Run `python book-tools/references.py` to rebuild the chapter reference lists and `python book-tools/references.py --check` to check that they agree with the bibliography. Where we could not confirm the exact title of a work, we give a short description in square brackets. To check the chapter titles, navigation and links, run `python -m unittest discover -s book-tools -v`.

To publish the same book on GitHub Pages, select **Deploy from a branch** and choose `main` and `/docs`. Readers see the same navigation, figures and code highlighting as in the local copy.
