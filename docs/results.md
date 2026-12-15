# Validation status
For the [database review](databases.md) we counted country and collection year entries directly in a published ATB metadata table. That count is independent of the pilot software. We have yet to validate the pilot against a sample from the original ENA exports or measure its performance on a laptop.
## Cumulative ATB metadata
We ran the [collection workflow](catalogue.md#local-workflow) on the Forde group’s compressed table covering r0.2 and 2024-08. It imported 2,440,377 distinct record IDs. The DuckDB view returned 1,381,588 records with both country and year, matching the [independent count](databases.md#country-and-collection-year-in-atb). A second run with the same inputs reused the partition and left the published manifest unchanged. The example study extract for 2020 with a recorded country contained 98,169 distinct record IDs.

The restart and overlap tests use excerpts from the [archive inventory](sources.md) as administrative records in temporary directories. The file registration test uses the inventory itself to check byte counts and checksums. We have yet to test a real PanMAN archive, a May 2025 metadata increment or a USB hard drive.
## What has been checked
The snapshot tests check that a CSV to Parquet round trip preserves the counts in two [published reference tables](sources.md). Those checks cover file handling and aggregation. They cannot verify the schema of a downloaded ENA table.

Tests for interrupted transfers, missing fields and invalid IDs run in temporary directories. The software never loads data from the test suite.
## Recognise older outputs
Old versions of the software offered a demonstration. Its sample records and performance reports are unsuitable for research. Keep those outputs out of your analysis.

The importer rejects the original demonstration CSVs by SHA-256 digest. Comparison also rejects snapshots whose manifests identify those inputs, even if you renamed the directories. This check cannot identify arbitrary edits or prove that any other file is genuine.

For a [new pilot](quickstart.md), keep the original export and its provenance. Compare field values and missingness against the source before interpreting the result.
