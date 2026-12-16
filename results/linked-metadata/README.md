# Linked metadata pilot
The [study](../../docs/results.md#linked-metadata) covers six tables. Each record in the ATB quality subset also appears in the full ATB table. GTDB accessions and ATB sample identifiers have different meanings. The MITE cross-references concern curated entries, independently of any predictions on ATB assemblies.
## Reproduction
Use Python 3.11 or later on Linux with the [pinned DuckDB release](../../pilot/requirements.txt). From the repository root, run the following command with a new report directory.

```sh
# Fetch missing public inputs, test restart and compare every field in file order.
python -m pilot.expanded ../linked-catalogue ../linked-report --download --audit
```

[The plan](../../pilot/expanded.toml) pins each input. [The SQL queries](../../pilot/sql/) produce the three summary CSVs. The first and second collection reports are in `initial.json` and `restart.json`. The audit checks the six delimited inputs against their Parquet partitions. For MITE these inputs are the identifier projections. See `outputs.json` for the input digests, output sizes and checksums.
## Files and reuse
| Files | Origin and terms |
| --- | --- |
| `atb_quality.csv` | Aggregate comparison of the [Forde group’s ATB tables](https://github.com/FordeGenomics/Metadata_AllTheBacteria/tree/0776371a03c1765caaa49e430f58771c755a2732/202408), based on [Hunt et al.](https://doi.org/10.1101/2024.03.08.584059). The authors have yet to specify redistribution terms for the two exports. The individual records remain outside Git. |
| `gtdb_r232.parquet`, `gtdb_coverage.csv` | Genome Taxonomy Database R232, [Parks et al.](https://doi.org/10.1093/nar/gkab776), via [Vitor C. Piro’s MultiTax table](https://github.com/pirovc/multitax/tree/5abbccd81a7b3f2d53e54999e28e7e438ca14e73/data/gtdb). Released here under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), following the [GTDB terms](https://github.com/Ecogenomics/gtdb.ecogenomic.org/blob/a5b8555d9ee18ca1ef621df160a3ff94b210befc/pages/licenses.vue). We named the four fields, converted the table to Parquet and summarised the lineages. MultiTax shortened the assembly accessions upstream. See the [MultiTax notice](LICENSE-MultiTax.txt). |
| `mite_entries.csv`, `mibig_links.csv`, `link_references.csv`, `mite_coverage.csv` | [MITE 1.33](https://github.com/mite-standard/mite_data/tree/5efda2149582c700da6ce68b05282c428bbb7018/mite_data), [Rutz et al.](https://doi.org/10.1093/nar/gkaf969), [CC0](https://creativecommons.org/publicdomain/zero/1.0/). We retained entry status, identifiers and citation strings from the published metadata. The MITE authors used MIBiG 4.0.1 as their reference. |
