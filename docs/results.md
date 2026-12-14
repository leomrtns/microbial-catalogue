# Pilot results

The pilot reproduced the published figure totals and passed a simulated comparison at 2,440,377 records. The evidence covers administrative metadata. No raw genome or annotation files were used.

## Published data

The ATB paper provides 20 aggregate rows for one figure. Summing those rows after a CSV to Parquet round trip gave the following counts.

| Reported category | Count |
| --- | ---: |
| Research | 589,437 |
| Surveillance | 974,978 |
| Unknown | 517,503 |
| **Total in the figure** | **2,081,918** |

Keeping the unknown category preserves roughly a quarter of the observations in this figure. These totals cannot establish how many annotations succeeded in either release.

A separate inventory from the ATB CLI repository contained 1,268 file entries. Its project labels comprised 580 named, 437 unknown and 251 mixed entries. All had a checksum listed. We checked the inventory data only. A further 20 synthetic sample records from the CLI test suite preserved all four dataset labels.

## Simulated release comparison

The two generated snapshots had four columns each. Record IDs, dataset labels, regions and dates were synthetic. The row counts mirror release 0.2 and the combined collection through August 2024.

| Check | Expected | Observed |
| --- | ---: | ---: |
| Existing IDs retained | 1,932,812 | 1,932,812 |
| Added IDs | 507,565 | 507,565 |
| Removed IDs | 0 | 0 |
| Region values changed | 19,329 | 19,329 |
| Region values filled | 19,329 | 19,329 |
| Region values lost | 19,329 | 19,329 |
| Dataset or date changes on shared IDs | 0 | 0 |

In each block of 100 original records, the simulation filled the first region, cleared the second and revised the third. The final partial block contained all three positions. A field can have as many additions as losses, so a single total for missing values would have hidden these changes.

## Measurements

One Linux cloud run on 14 December 2026 used Python 3.12.14 and DuckDB 1.5.6. Each DuckDB connection had two threads and a 512 MB memory limit.

| Measurement | Observed |
| --- | ---: |
| First import | 1.406 s |
| Second import | 1.302 s |
| Compare both snapshots, including checksums | 0.326 s |
| Entire demo, including simulated CSV generation | 4.848 s |
| Peak resident memory of the Python process | 555.6 MiB |
| Second CSV | 91,572,948 bytes |
| Second Parquet file | 3,655,198 bytes |

The memory limit applies to DuckDB's managed memory. The operating system measured the full process, including Python and allocations outside that limit. The repeated synthetic values compress particularly well.

These results do not estimate the size or speed of a catalogue of real annotations. The run did not measure USB disk performance. Use [the scale demo](quickstart.md) to measure your own system with the same workload.
