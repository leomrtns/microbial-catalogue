# Validation status
For the [database review](databases.md) we counted country and collection year entries directly in a published ATB metadata table. That count is independent of the pilot software. We have yet to validate the pilot against a sample from the original ENA exports or measure its performance on a laptop.
## Linked metadata
The [expanded study](catalogue.md#reproduce-the-linked-tables) retained the original **2,440,377 ATB assemblies**. Across six tables we compared 5,689,246 rows with their delimited inputs. The [audit](https://github.com/leomrtns/microbial-catalogue/blob/main/results/linked-metadata/audit.json) found no differences in the values or the row order. The second ATB table is a subset, GTDB uses a separate identifier system and the other three tables record entries or relationships. Adding these counts would give a misleading estimate of genome diversity.

| Table | Rows | Observation |
| --- | ---: | --- |
| `records` | 2,440,377 | One ATB assembly from r0.2 or the August 2024 increment |
| `atb_hq` | 2,346,079 | One assembly in the Forde group’s separate high-quality export |
| `gtdb_r232` | 901,341 | One shortened genome accession with its classification |
| `mite_entries` | 563 | One MITE accession and its status |
| `mibig_links` | 357 | One published MITE and MIBiG accession pair |
| `link_references` | 529 | One citation attached to an accession pair |

For ATB, the high-quality export matched the records marked `T` in all six fields. The remaining 94,298 assemblies stayed in the catalogue. Both tables come from the same authors, so agreement checks consistency within their release.

The [GTDB](genomes.md#genome-taxonomy-database) table included 878,998 bacterial and 22,343 archaeal records. Each of the 199,923 full taxonomic lineages had one designated representative. Of these lineages, 139,297 contained only one accession and 40,138 included more than one NCBI taxon identifier. The latter accounted for 690,486 accessions. The NCBI identifier can refer to a more specific taxon. We would lose those distinctions by storing only the identifier of the GTDB representative.

The 357 links in [MITE 1.33](specialist.md#mite-cross-references) involved **172 MIBiG accessions**. The 348 linked active entries referred to 169 clusters and the nine linked retired entries to eight. Five clusters appeared in both groups. We retained 206 MITE entries with no recorded link. Among 529 citation rows, 314 distinct source strings reduced to 313 after removing surrounding whitespace and 308 after also ignoring case. These are counts of identifier strings. Each original spelling remains available for inspection.

The [report directory](https://github.com/leomrtns/microbial-catalogue/tree/main/results/linked-metadata) includes the open tables and aggregate results, with [source and reuse details](sources.md#linked-tables). The first run built six partitions. The restart reused all six and left the published manifest unchanged. A clean build produced the same report files byte for byte with DuckDB 1.5.6. The audit compares the three MITE tables with their CSV projections. We also checked the counts independently against the underlying MITE records.

The study covers the published cross-references to MIBiG 4.0.1. We have yet to test the region tables against the original GECCO files, link BGC predictions to ATB loci or measure performance on a USB disk.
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
The snapshot tests check that a CSV to Parquet round trip preserves the counts in two [published reference tables](sources.md#test-data-provenance). The download and missingness tests use published ATB dates and quality flags. The relationship tests use the MITE accession pairs and their references. Those checks cover file handling and aggregation. They cannot verify the schema of a downloaded ENA table.

Tests for interrupted transfers, missing fields and invalid IDs run in temporary directories. The software never loads data from the test suite.
## Recognise older outputs
Old versions of the software offered a demonstration. Its sample records and performance reports are unsuitable for research. Keep those outputs out of your analysis.

The importer rejects the original demonstration CSVs by SHA-256 digest. Comparison also rejects snapshots whose manifests identify those inputs, even if you renamed the directories. This check cannot identify arbitrary edits or prove that any other file is genuine.

For a [new pilot](quickstart.md), keep the original export and its provenance. Compare field values and missingness against the source before interpreting the result.
