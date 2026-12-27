# Country and year of collection in AllTheBacteria
How does the number of assemblies we can study change if we require a country of collection as well as a year? We used the Forde group’s combined export of AllTheBacteria release 0.2 and the August 2024 increment. See the [study and its references](../../docs/results.md#cumulative-atb-metadata) for the selection criteria and interpretation.
## Reading the report
| To check | Files |
| --- | --- |
| Which assemblies had a recorded country or year | [Counts for the four possible combinations](coverage.csv) |
| How coverage varied from year to year | [Annual counts](coverage_by_year.csv) and [the query we used](coverage_by_year.sql) |
| Which records we selected for the 2020 example | [Selection query](selection.sql) |
| Which files we imported and reused | [Study plan](../atb-202408.toml), [first import](initial.json), [second import](restart.json) and [software versions and checksums](outputs.json) |

## Reproduction
Follow the [offline checks](../README.md#offline-checks) to compare the published tables and figures. To [repeat the counts from the original records](../../docs/results.md#reproducing-the-counts), you will need the Forde export identified in the study plan. We could not establish permission to redistribute individual records.
