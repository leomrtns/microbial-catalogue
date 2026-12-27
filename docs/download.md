# Download public metadata
Suppose a researcher reported collecting a sample between March and May 2020. For an annual count we can assign the sample to 2020. For a monthly count we have no way of choosing between March, April and May. In this chapter we compare two sources of collection dates and explain how to download the original descriptions with the Python program we developed for the metadata pilot.

The Forde group extracted countries and collection years from the metadata for AllTheBacteria (ATB), the assembly project described by [Hunt et al. (2024)](#ref-hunt-2024). You can use their table to compare the countries where researchers collected samples in different years. To see whether someone reported an exact date or a range of dates, you need the original text. The Forde group’s table omits that wording, as well as the original descriptions of places.

If you use the Forde export, follow the instructions for the [collection command](catalogue.md#run-with-the-published-metadata). The file is a compressed table with tabs between fields. The separate `snapshot` command expects a comma-separated file (CSV) with a `record_id` column.

To examine the original descriptions, use the [Python downloader](https://github.com/leomrtns/microbial-catalogue/blob/main/experiments/metadata_pilot/download_metadata.py) on a computer with access to the Open Science Framework (OSF). The ATB team deposited historical copies of European Nucleotide Archive (ENA) metadata there. You can examine the collection dates and locations without downloading sequence files in FASTA format or annotations from Bakta.
## Run on Linux
Run the commands below from the repository’s top directory using Python 3.11 or later. If you installed the pilot earlier, you only need to activate its virtual environment with `. .venv/bin/activate`.

```sh
# Create an isolated Python environment and activate it in this shell.
python3 -m venv .venv
. .venv/bin/activate
# Install the packages required by the pilot in that environment.
python -m pip install -r experiments/metadata_pilot/requirements.txt
```

Choose a directory with several GiB free for the complete tables, even if you only want to read a few records. The command below saves the files in a directory beside the repository. To use a USB disk, replace `../atb-metadata` with a path on the mounted drive.

```sh
# Fetch the selected tables and write a small CSV alongside the full files.
python -m experiments.metadata_pilot.download_metadata ../atb-metadata --preview
```

The script processes one table at a time and contacts OSF only for files you do not already have. Omit `--preview` if you only need the original tables and a summary. To list the filenames without downloading or writing anything, use `--plan`.
### What to share
| File | Contents |
| --- | --- |
| `metadata-summary.json` | You can share the file sizes, SHA-256 checksums, row counts and summaries of field coverage and date formats without sharing individual records. |
| `metadata-preview.csv` | If requested, up to the first 50 rows of each table. Review the country, date and instrument platform values before sharing. |
| `ena_*.parquet` | Complete original metadata tables. Keep these on your computer. |

The script omits the original accessions from the preview. It identifies a row by the name of the snapshot and a row number starting at 01 for each source table. **Never use the preview IDs to match observations across releases.** The first few rows are useful for seeing how the authors recorded a value, but you cannot assume they are representative. For instance, a country field may name a town as well as a country.

You can save the preview as a [pilot snapshot](snapshots.md). Use a new directory each time.

```sh
# Import the preview and save the table and its description together.
python -m experiments.metadata_pilot snapshot ../atb-metadata/metadata-preview.csv ../preview-v1
```
## Which files are included
By default the script downloads the three tables listed below. The ATB team describe [which metadata they had obtained by August 2024](https://github.com/AllTheBacteria/ATB_website/blob/main/src/content/docs/docs/metadata_sqlite.md#L57-L88). We used the file identifiers from their [official list of sources](https://github.com/AllTheBacteria/atb-cli/blob/cce6a82ac6b1a878cb3efb54aa760c74895cbfca/internal/sources/sources.go#L42-L47).

| Snapshot | Local file | Meaning |
| --- | --- | --- |
| 2024-08-01 | `ena_20240801.parquet` | ENA run metadata as of 1 August 2024 |
| 2024-06-25 | `ena_20240625.parquet` | Earlier snapshot from 25 June 2024 |
| 661k | `ena_661k.parquet` | Records from the earlier 661k collection, with fewer metadata columns |

**Do not add the row counts of the three tables.** Each row describes a sequencing run. A run may appear in several snapshots, and a sample may have been sequenced more than once. The two dated snapshots also include runs for which ATB did not release an assembly. To find out which assemblies were successfully annotated, you need separate records of the annotation results.

To start with one table, specify its label after `--snapshot`. You can repeat the option to select several tables.

```sh
# Limit the download and preview to the table for the specified date.
python -m experiments.metadata_pilot.download_metadata ../atb-metadata --snapshot 2024-08-01 --preview
```
## Read the summary
In `metadata-summary.json`, look under `nonblank` for the number of rows with a value in each column. The script ignores spaces at either end of a value. It counts text such as `unknown` as a value, so you may find fewer usable locations than nonblank entries.

A count of zero means that the column was present but every entry was blank. A JSON `null` means that the table had no such column. The distinction also applies to optional columns such as host and isolation source. You can see how often these fields were filled in without disclosing the values in the summary. In the preview an absent column and a blank cell both appear as empty cells. Use the summary to distinguish them.

The `country_and_date` count includes a row only if both fields are nonblank. If either column is absent the result is `null`. Under `date_formats` you can see how many nonblank entries follow the patterns `YYYY`, `YYYY-MM` and `YYYY-MM-DD`. Other text is counted separately. The script leaves partial dates as supplied and checks the form of each entry without testing whether it is a valid calendar date.
## Offline use and interruptions
If you already have the tables, put them in the chosen directory under the filenames listed above. In offline mode the script stops if any selected file is missing.

```sh
# Read the local copies and create the preview without contacting the archive.
python -m experiments.metadata_pilot.download_metadata ../atb-metadata --offline --preview
```

If OSF denies access, the script stops without retrying. During a download the script writes to a temporary file. Only after the transfer and the checks on the table succeed does it move the file to its final location. If the transfer breaks off, you keep the completed tables. The next time you run the command, the download of the missing table starts again from the beginning.

After a successful run, `metadata-summary.json` describes only the tables you selected on that run. A previous CSV preview stays in place unless you request a new one with `--preview`. After a failure you may still see reports from an earlier run. Check the exit status and the list of files before sharing a report.

When the script finds a local table listed in the previous summary, it recalculates the SHA-256 checksum and compares the two values. If they differ, it stops. We calculate these checksums locally. We have no signature from the publisher to authenticate the files.

We tested the script with local files and simulated interruptions. We have yet to verify a complete transfer from OSF. For the empirical comparison of country and year we used the Forde group’s table, which you can obtain independently of OSF.
## References
<a id="ref-hunt-2024"></a>Hunt et al. (2024). [AllTheBacteria, bacterial isolate genomes from public sequencing archives]. *bioRxiv, preprint*. [doi:10.1101/2024.03.08.584059](https://doi.org/10.1101/2024.03.08.584059)
