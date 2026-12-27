# Linked metadata pilot
In the [study of linked metadata](../../docs/results.md#linked-metadata) we imported six tables. We found every assembly in the high-quality subset of AllTheBacteria (ATB) in the complete ATB table as well. The identifiers in the Genome Taxonomy Database (GTDB) refer to assemblies. We cannot infer which ATB sample they came from by comparing them with sample identifiers.

The remaining three tables describe enzymes in MITE, their links to biosynthetic gene clusters in MIBiG and the publications the MITE curators cited for each link. We used the curators’ records independently of any predictions for the ATB assemblies.
## Reproduction
Install the [specified version of DuckDB](../metadata_pilot/requirements.txt) under Python 3.11 or later on Linux. Run this command from the repository root. Choose a new directory for the report on each run.

```sh
# Fetch missing public inputs, test restart and compare every field in file order.
python -m experiments.metadata_pilot.expanded ../linked-catalogue ../linked-report --download --audit
```

We recorded the source and checksum of each input in [the plan](../linked-metadata.toml). To see how we calculated the three summary tables, read the [SQL queries](queries/). Compare `initial.json` with `restart.json` to see which tables the program imported on the first run and which it reused on the second.

With `--audit` the program compares each field in the six input tables with the corresponding value in the saved Parquet files. For MITE the comparison starts with the tables of identifiers, status and citations that we extracted from the original records. See `outputs.json` for the input checksums and the sizes and checksums of the outputs.
## Files and reuse
| Files | Origin and terms |
| --- | --- |
| `atb_quality.csv` | We compared counts from the [Forde group’s ATB tables](https://github.com/FordeGenomics/Metadata_AllTheBacteria/tree/0776371a03c1765caaa49e430f58771c755a2732/202408), derived from the collection described by [Hunt et al. (2024)](../../docs/results.md#ref-hunt-2024). We could not establish the terms for redistributing the two exports, so we have omitted the individual records. |
| `gtdb_r232.parquet`, `gtdb_coverage.csv` | We obtained release R232 of GTDB ([Parks et al., 2022](../../docs/results.md#ref-parks-2022)) from [Vitor C. Piro’s MultiTax table](https://github.com/pirovc/multitax/tree/5abbccd81a7b3f2d53e54999e28e7e438ca14e73/data/gtdb). We distribute the files under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), following the [GTDB terms](https://github.com/Ecogenomics/gtdb.ecogenomic.org/blob/a5b8555d9ee18ca1ef621df160a3ff94b210befc/pages/licenses.vue). We named the four fields, converted the table to Parquet and summarised the lineages. The MultiTax authors had already shortened the assembly accessions. See the [MultiTax notice](LICENSE-MultiTax.txt). |
| `mite_entries.csv`, `mibig_links.csv`, `link_references.csv`, `mite_coverage.csv` | [MITE 1.33](https://github.com/mite-standard/mite_data/tree/5efda2149582c700da6ce68b05282c428bbb7018/mite_data), [Rutz et al. (2026)](../../docs/results.md#ref-rutz-2026), [CC0](https://creativecommons.org/publicdomain/zero/1.0/). We retained entry status, identifiers and citation strings from the published metadata. The MITE authors used MIBiG 4.0.1 as their reference. |
