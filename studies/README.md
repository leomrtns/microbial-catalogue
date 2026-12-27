# Reproducing the handbook studies
Start from the repository root with the [pilot environment](../docs/quickstart.md#install) active. Each row below points to the single account of an investigation in the handbook. The archived reports in [results/](../results/) retain the inputs or their checksums, the units counted and the evidence for each comparison.

| Study | Where to find the calculation | What is available in Git |
| --- | --- | --- |
| [Country and collection year](../docs/results.md#cumulative-atb-metadata) | [Input plan](../pilot/atb.toml), [annual query](../results/atb-202408/coverage_by_year.sql) and [selection](../results/atb-202408/selection.sql) | [ATB aggregates and manifests](../results/atb-202408/). Redistribution terms for the original Forde exports are unclear. |
| [Linked metadata](../docs/results.md#linked-metadata) | [Input plan](../pilot/expanded.toml), [report script](../pilot/expanded.py), [MITE projection](../pilot/mite.py) and [summary queries](../pilot/sql/) | [Audit, open tables and summaries](../results/linked-metadata/). The licence notices accompany the report. |
| [Public inventories](../docs/inventories.md) | [Input verification and script extraction](inventories.py) | The chapter contains the exact examples. The cited source files are external. |
| [Surveillance totals](../docs/results.md#representation-of-surveillance-studies) | Python example in the study | [Projected counts by group](../tests/data/study_counts.csv) and [source attribution](../docs/sources.md#published-summary). |

## Offline checks
Run the following command without downloading any inputs.

```sh
python studies/check.py
```

[check.py](check.py) reconciles the annual totals with the four combinations of country and year availability. It checks the two tables and both percentage figures against the chapter, including the denominator used for each percentage. This can reveal a stale figure or a mismatch between published summaries. It cannot detect an error common to both summaries in the original import.

The same check repeats the surveillance totals using the shared projection and verifies the share contributed by the largest group.

For the linked report the script runs the [open data tests](../tests/test_expanded.py), which check file sizes, digests and restart records, then recalculate the GTDB and MITE summaries with the published SQL. It compares audited row counts with the handbook and counts the MIBiG accessions shared by active and retired entries. The publication also retains the individual MITE citation strings. The archive contains no individual ATB records from either Forde export.
## Repeating the source comparisons
For the [ATB study](../docs/results.md#reproducibility-of-the-atb-study), follow the [import instructions](../docs/catalogue.md#run-with-the-published-metadata) and [save a study view](../docs/catalogue.md#make-a-small-study-view). The chapter includes an independent count of the original compressed table. The source revision, software versions and two Parquet checksums are in [outputs.json](../results/atb-202408/outputs.json).

For the [linked study](../docs/results.md#reproducibility-of-the-linked-study), use the [report command](../docs/catalogue.md#reproduce-the-linked-tables) with a new report directory and the audit enabled. The audit compares the delimited records with their imported values. Access to the complete exports is necessary to repeat this step.

For the [inventory examples](../docs/inventories.md#reproducing-the-examples), verify the text files before running the examples. Keep the local copies outside Git.
## Adding a study or revisiting a release
Preserve each published report. Give a new run its own destination and record its input versions, checksums, software, query, inclusion rule and denominator. Cite the source and its reuse terms. Put the interpretation and reproducibility instructions together in one section and link to it from the relevant scientific chapter. Add the entry to this index without repeating the measurements. Extend the relevant offline check when adding a new table or figure.
