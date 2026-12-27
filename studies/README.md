# Reproducing the handbook studies
To repeat a calculation, start with the handbook section linked in the first column. The remaining columns point to the code and the files you can use to check the results. In the archived reports under [results/](../results/) we identify what we counted and which files we used. Where we could not redistribute an input file, we give its checksum.

Run the commands from the repository root with the [pilot environment](../docs/quickstart.md#install) active.

| Study | Where to find the calculation | What is available in Git |
| --- | --- | --- |
| [Country and collection year](../docs/results.md#cumulative-atb-metadata) | [Source files and releases](../pilot/atb.toml), [query for the annual counts](../results/atb-202408/coverage_by_year.sql) and [query for the study extract](../results/atb-202408/selection.sql) | [AllTheBacteria (ATB) counts and import records](../results/atb-202408/). The terms for redistributing the original Forde exports are unclear. |
| [Linked metadata](../docs/results.md#linked-metadata) | [Input files and table definitions](../pilot/expanded.toml), [report script](../pilot/expanded.py), [script to extract MITE records](../pilot/mite.py) and [queries for the summaries](../pilot/sql/) | [Record of the audit, tables available for reuse and summaries](../results/linked-metadata/). We include the licence notices with the report. |
| [Public inventories](../docs/inventories.md) | [Script to verify the files and extract the examples](inventories.py) | You can copy the code directly from the chapter. You will need to obtain the six text files from the cited sources. |
| [Surveillance totals](../docs/results.md#representation-of-surveillance-studies) | Python example in the chapter | [Counts by species with the species names removed](../tests/data/study_counts.csv) and [source of the counts](../docs/sources.md#published-summary). |

## Offline checks
To check the results using only the files in the repository, run the following command.

```sh
python studies/check.py
```

For ATB, [check.py](check.py) adds up the annual counts and the records without a collection year. It compares the totals with the published counts for assemblies with both a country and a year, a country alone, a year alone or neither. The script checks the two tables and the percentages in both figures in the chapter, including the denominator for each percentage.

If you update the tables and overlook one of the figures, you can find the discrepancy this way. If we made the same mistake in both summaries when we imported the data, we cannot detect it by comparing the summaries.

For the surveillance example we include the number of observations in each group. The script sums the counts, calculates the proportion of surveillance observations in the largest group and checks those values against the chapter.

For the study of linked metadata, the script runs the [tests on the published files](../tests/test_expanded.py). These compare file sizes and checksums with the values in the report and check which tables the software reused on restart. We supply the tables for the Genome Taxonomy Database (GTDB) and Minimum Information about a Tailoring Enzyme (MITE), including the original text of the MITE citations. The tests run the published SQL queries on these tables and compare the resulting summaries with the archived files.

The script also compares the number of rows in the original audit with the numbers in the chapter. It counts how many MIBiG gene cluster records the MITE curators linked to both active and retired entries. You cannot repeat the original audit offline with the repository alone, because we could not include the individual ATB records from either Forde export.
## Repeating the source comparisons
For the [ATB study](../docs/results.md#reproducibility-of-the-atb-study), follow the [import instructions](../docs/catalogue.md#run-with-the-published-metadata) and [save a study view](../docs/catalogue.md#make-a-small-study-view) containing the selected records. In the chapter we also show how to count the rows directly in the compressed source table, independently of the pilot. In [outputs.json](../results/atb-202408/outputs.json) you can find the source revision, the versions of the software we used and the checksums of the two Parquet files.

To repeat the [study of linked metadata](../docs/results.md#reproducibility-of-the-linked-study), use the [report command](../docs/catalogue.md#reproduce-the-linked-tables) with a new directory for your results. Leave the audit enabled. You will need the complete exports because the software compares every imported field with the corresponding value in the original text file.

For the [inventory examples](../docs/inventories.md#reproducing-the-examples), compare the checksums of the downloaded files with the recorded checksums before running the code in the chapter. Keep your copies of the files outside Git.
## Adding a study or revisiting a release
Keep the published report and save the results of each new run in a separate directory. Record which versions of the input files and software you used, along with the checksums of the inputs and the query you ran. State which records you included and how you chose the denominator for each estimate. Cite the source and specify the terms for reusing the files.

In the handbook, explain the results and how to reproduce them in the same section. Link to that section from the relevant scientific chapter and add a row to this index. Keep the measurements in the study section so that you can revise them in one place. If you add a table or figure, extend the relevant offline check to cover it.
