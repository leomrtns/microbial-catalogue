# Validation status
For the [database review](databases.md) we counted country and collection year entries directly in a published ATB metadata table. That count is independent of the pilot software. We have yet to validate the pilot against a sample from the original ENA exports or measure its performance on a laptop.
## Cumulative ATB metadata
We ran the [collection workflow](catalogue.md#local-workflow) on the [Forde group’s table](genomes.md#forde-group-metadata) covering [AllTheBacteria](https://doi.org/10.1101/2024.03.08.584059) releases r0.2 and 2024-08 combined. All 2,440,377 assembly identifiers were distinct. We compared all six fields in every Parquet row with the original compressed TSV and found no differences.

The [pilot outputs](https://github.com/leomrtns/microbial-catalogue/tree/main/results/atb-202408) include the following files.

| File | Interpretation |
| --- | --- |
| `coverage.csv` | All four combinations of country and year availability. Both were recorded for 1,381,588 assemblies, matching the [independent count](databases.md#country-and-collection-year-in-atb). |
| `coverage_by_year.csv` and `coverage_by_year.sql` | Counts of assemblies with and without a recorded country by collection year. The final row retains 988,399 undated assemblies. |
| `selection.sql` | The study extract retained 98,169 of 102,575 assemblies dated 2020. The remaining 4,406 lacked a country. The saved extract matched the query in both directions, including multiplicities. |
| `initial.json` and `restart.json` | The first run built one partition. The second run reused it and left the published manifest unchanged. |
| `outputs.json` | Source and software revisions, SHA-256 digests, file sizes and distinct ID counts. A fresh import produced a byte-identical full Parquet file. |

The Forde group uses the text `NA` for missing values. The partition manifest counts nulls, so its field counts alone would understate missingness. Both coverage tables treat `NA` as missing.

The curated tables have no explicit redistribution licence in the cited revision. The repository contains the aggregate outputs. The [local workflow](catalogue.md#run-with-the-published-metadata) reproduces the full Parquet file and the [2020 extract](catalogue.md#make-a-small-study-view) from the public source.
### Scope of testing
The restart and overlap tests use excerpts from the [archive inventory](sources.md) as administrative records in temporary directories. The file registration test uses the inventory itself to check byte counts and checksums. We have yet to test a real PanMAN archive, a May 2025 metadata increment or a USB hard drive.
## What has been checked
The snapshot tests check that a CSV to Parquet round trip preserves the counts in two [published reference tables](sources.md). Those checks cover file handling and aggregation. They cannot verify the schema of a downloaded ENA table.

Tests for interrupted transfers, missing fields and invalid IDs run in temporary directories. The software never loads data from the test suite.
## Recognise older outputs
Old versions of the software offered a demonstration. Its sample records and performance reports are unsuitable for research. Keep those outputs out of your analysis.

The importer rejects the original demonstration CSVs by SHA-256 digest. Comparison also rejects snapshots whose manifests identify those inputs, even if you renamed the directories. This check cannot identify arbitrary edits or prove that any other file is genuine.

For a [new pilot](quickstart.md), keep the original export and its provenance. Compare field values and missingness against the source before interpreting the result.
