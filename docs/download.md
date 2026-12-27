# Download public metadata
A comparison by year and country can use the Forde group’s curated AllTheBacteria (ATB) metadata. For a study of uncertainty in the date or the place of collection, the original text matters. Those strings are absent from the curated table. For the scope of the assembly project, see [Hunt et al. (2024)](#ref-hunt-2024). The snapshot command expects a CSV with a `record_id` column, so it cannot import this compressed tab-separated table directly. The [collection command](catalogue.md#run-with-the-published-metadata) can read it using the supplied ATB plan.

Use the [Python downloader](https://github.com/leomrtns/microbial-catalogue/blob/main/pilot/download_metadata.py) on a computer with access to the Open Science Framework (OSF). It fetches historical European Nucleotide Archive (ENA) metadata published by ATB. You can check geography and collection dates without your Bakta or FASTA archives.
## Run on Linux
Start in the repository root with Python 3.11 or newer. If you already installed the pilot, activate its virtual environment and skip the installation steps.

```sh
# Create an isolated Python environment and activate it in this shell.
python3 -m venv .venv
. .venv/bin/activate
# Install the packages required by the pilot in that environment.
python -m pip install -r pilot/requirements.txt
```

Choose a dedicated output directory with several GiB free. The default example writes beside the repository. To use a USB disk, replace `../atb-metadata` with a directory on the mounted drive.

```sh
# Fetch the selected tables and write a small CSV alongside the full files.
python pilot/download_metadata.py ../atb-metadata --preview
```

The script reads one table at a time. It contacts OSF only for missing files. Omit `--preview` if you only want the original tables and a summary. To see the planned filenames without any network requests or writes, use `--plan`.
### What to share
| File | Contents |
| --- | --- |
| `metadata-summary.json` | File sizes, SHA-256 digests, row counts, field coverage and date formats. No individual records. |
| `metadata-preview.csv` | Optional first 50 rows per table. Review the actual country, date and instrument platform values before sharing. |
| `ena_*.parquet` | Complete original metadata tables. Keep these on your computer. |

The preview uses a snapshot label and a local ordinal for each record ID. It omits original accessions. Country strings may include a more specific location. These rows illustrate the format and are not a representative sample. **Never use the preview IDs to match observations across releases.** You can import the preview into a new [pilot snapshot](snapshots.md).

```sh
# Save the existing preview as a checked Parquet table in a new directory.
python -m pilot snapshot ../atb-metadata/metadata-preview.csv ../preview-v1
```
## Which files are included
The selection follows ATB's [account of the metadata available through August 2024](https://github.com/AllTheBacteria/ATB_website/blob/main/src/content/docs/docs/metadata_sqlite.md#L57-L88). File IDs come from the [official ATB CLI source list](https://github.com/AllTheBacteria/atb-cli/blob/cce6a82ac6b1a878cb3efb54aa760c74895cbfca/internal/sources/sources.go#L42-L47).

| Snapshot | Local file | Meaning |
| --- | --- | --- |
| 2024-08-01 | `ena_20240801.parquet` | ENA run metadata as of 1 August 2024 |
| 2024-06-25 | `ena_20240625.parquet` | Earlier snapshot from 25 June 2024 |
| 661k | `ena_661k.parquet` | Legacy cohort with fewer metadata columns |

**Do not add these row counts together.** The snapshots overlap. A run can appear in several snapshots, and a sample can have several runs. The dated snapshots include runs outside the ATB assembly releases. These files alone cannot establish which samples received successful annotations.

For a smaller initial check, select a single snapshot. Repeat the option to select several.

```sh
# Limit the download and preview to the table for the specified date.
python pilot/download_metadata.py ../atb-metadata --snapshot 2024-08-01 --preview
```
## Read the summary
`nonblank` counts entries after trimming whitespace. A JSON `null` means the column was absent. Zero means the column existed but contained no nonblank values. Text placeholders such as `unknown` count as nonblank. The summary also checks for optional fields such as host and isolation source without copying their values.

`country_and_date` counts rows containing both fields. `date_formats` distinguishes year, year and month, full date, and other text by format only. A partial date stays partial. A matching format does not certify a valid calendar date.
## Offline use and interruptions
Use the same filenames to check tables you already have. Offline mode fails if a selected file is missing.

```sh
# Read the local copies and create the preview without contacting the archive.
python pilot/download_metadata.py ../atb-metadata --offline --preview
```

The script stops on an HTTP denial. It never retries automatically. After an interrupted transfer, completed files remain available. An incomplete file is never promoted to a finished table. A later invocation starts the missing file from the beginning.

A successful run replaces the summary for the selected files. Only `--preview` updates the CSV. After a failed run, earlier reports may remain. Check the exit status before sharing. SHA-256 values detect changes to files listed in the previous report. They are locally calculated, not publisher signatures.

The tests cover local files and interrupted transfers. A live download from OSF remains unverified. The empirical study of country and year uses the Forde group’s curated table and can be repeated independently of OSF.
## References
<a id="ref-hunt-2024"></a>Hunt et al. (2024). [AllTheBacteria, bacterial isolate genomes from public sequencing archives]. *bioRxiv, preprint*. [doi:10.1101/2024.03.08.584059](https://doi.org/10.1101/2024.03.08.584059)
