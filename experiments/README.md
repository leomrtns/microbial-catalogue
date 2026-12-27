# Reproducing the studies in Part IV
For each study, follow the first link in its row to read what we counted and why. Use the other two columns to find the calculation and compare your results with ours. The archived reports identify the original files by checksum, including files that we could not redistribute.

| Study | Where to find the calculation | What is available in Git |
| --- | --- | --- |
| [Country and collection year](../docs/results.md#cumulative-atb-metadata) | [Source files and releases](atb-202408.toml), [query for the annual counts](atb-202408/coverage_by_year.sql) and [query for the study extract](atb-202408/selection.sql) | [AllTheBacteria (ATB) counts and import records](atb-202408/). The terms for redistributing the original Forde exports are unclear. |
| [Linked metadata](../docs/results.md#linked-metadata) | [Input files and table definitions](linked-metadata.toml), [report script](metadata_pilot/expanded.py), [script to extract MITE records](metadata_pilot/mite.py) and [queries for the summaries](linked-metadata/queries/) | [Record of the audit, tables available for reuse and summaries](linked-metadata/). We include the licence notices with the report. |
| [Public inventories](../docs/inventories.md) | [Script to verify the files and extract the examples](inventories.py) | You can copy the code directly from the chapter. You will need to obtain the six text files from the cited sources. |
| [Surveillance totals](../docs/results.md#representation-of-surveillance-studies) | Python example in the chapter | [Counts by species with the species names removed](example-data/study_counts.csv) and [source of the counts](../docs/sources.md#published-summary). |

Each study plan has the same name as its report directory. For example, [atb-202408.toml](atb-202408.toml) identifies the source table. In [atb-202408](atb-202408/) you’ll find the queries and the resulting counts.

In [example-data](example-data/) we keep the small tables used in the book, with [an account of how we prepared them](../docs/sources.md#test-data-provenance). The [metadata_pilot](metadata_pilot/) directory contains the Python program and [tests of its behaviour](metadata_pilot/tests/).

If you are using commands from an earlier edition, replace `python -m pilot` with `python -m experiments.metadata_pilot` and use `experiments.metadata_pilot` in Python imports. The plans formerly called `atb.toml` and `expanded.toml` are now `atb-202408.toml` and `linked-metadata.toml`. Their contents and the paths they specify for external data are unchanged.
## Offline checks
Run all commands from the root of the repository with the [pilot environment](../docs/quickstart.md#install) active. With the following command you can check the published results using only files in the repository.

```sh
python experiments/check.py
```

For ATB, [check.py](check.py) adds up the annual counts and the records without a collection year. It compares the totals with the published counts for assemblies with both a country and a year, a country alone, a year alone or neither. The script checks the two tables and the percentages in both figures in the chapter, including the denominator for each percentage.

If you update the tables and overlook one of the figures, you can find the discrepancy this way. If we made the same mistake in both summaries when we imported the data, we cannot detect it by comparing the summaries.

For the surveillance example we include the number of observations in each group. The script sums the counts, calculates the proportion of surveillance observations in the largest group and checks those values against the chapter.

For the study of linked metadata, the script runs the [tests on the published files](metadata_pilot/tests/test_expanded.py). These compare file sizes and checksums with the values in the report and check which tables the software reused on restart. We supply the tables for the Genome Taxonomy Database (GTDB) and Minimum Information about a Tailoring Enzyme (MITE), including the original text of the MITE citations. The tests run the published SQL queries on these tables and compare the resulting summaries with the archived files.

The script also compares the number of rows in the original audit with the numbers in the chapter. It counts how many MIBiG gene cluster records the MITE curators linked to both active and retired entries. You cannot repeat the original audit offline with the repository alone, because we could not include the individual ATB records from either Forde export.
## Repeating the source comparisons
For the [ATB study](../docs/results.md#reproducibility-of-the-atb-study), follow the [import instructions](../docs/catalogue.md#run-with-the-published-metadata) and [save a study view](../docs/catalogue.md#make-a-small-study-view) containing the selected records. In the chapter we also show how to count the rows directly in the compressed source table, independently of the pilot. In [outputs.json](atb-202408/outputs.json) you can find the source revision, the versions of the software we used and the checksums of the two Parquet files.

To repeat the [study of linked metadata](../docs/results.md#reproducibility-of-the-linked-study), use the [report command](../docs/catalogue.md#reproduce-the-linked-tables) with a new directory for your results. Leave the audit enabled. You will need the complete exports because the software compares every imported field with the corresponding value in the original text file.

For the [inventory examples](../docs/inventories.md#reproducing-the-examples), compare the checksums of the downloaded files with the recorded checksums before running the code in the chapter. Keep your copies of the files outside Git.
## Adding a study or revisiting a release
Keep the published report and save the results of each new run in a separate directory. Record which versions of the input files and software you used, along with the checksums of the inputs and the query you ran. State which records you included and how you chose the denominator for each estimate. Cite the source and specify the terms for reusing the files.

In Part IV, explain the results and how to reproduce them in the same section. Add a row to this index. Keep the measurements in that section so that you can revise them in one place. If you add a table or figure, extend the relevant offline check to cover it.
