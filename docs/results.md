# Validation status

The sample-level pilot is pending a real metadata export. There are no validated estimates yet for sample coverage, import speed, memory use or storage on a laptop.

## What has been checked

The snapshot tests check that a CSV to Parquet round trip preserves the counts in two [published reference tables](sources.md). Those checks cover file handling and aggregation. They cannot verify the schema of a downloaded ENA table.

Tests for interrupted transfers, missing fields and invalid IDs run in temporary directories. The software never loads data from the test suite.

## Recognise older outputs

Old versions of the software offered a demonstration. Its sample records and performance reports are unsuitable for research. Keep those outputs out of your analysis.

The importer rejects the original demonstration CSVs by SHA-256 digest. Comparison also rejects snapshots whose manifests identify those inputs, even if you renamed the directories. This check cannot identify arbitrary edits or prove that any other file is genuine.

For a [new pilot](quickstart.md), keep the original export and its provenance. Compare field values and missingness against the source before interpreting the result.
