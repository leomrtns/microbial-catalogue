# Data sources

The [three CSV files](https://github.com/leomrtns/microbial-catalogue/tree/main/pilot/data) describe three separate populations. Each uses local row numbers. Never join the files by row number or treat their IDs as stable across releases.

The inventory and sample examples come from public test material in [AllTheBacteria/atb-cli](https://github.com/AllTheBacteria/atb-cli/tree/cce6a82ac6b1a878cb3efb54aa760c74895cbfca/). The third file contains aggregate counts from the ATB paper.

## File inventory

`inventory.csv` contains all 1,268 rows of the published [inventory TSV](https://raw.githubusercontent.com/AllTheBacteria/atb-cli/cce6a82ac6b1a878cb3efb54aa760c74895cbfca/testdata/atb_agc_files.tsv) in source order. Each row has a new ordinal ID starting at `file-0001`. The source project label `unknown` stays `unknown`, `mixed_species` becomes `mixed`, and all other labels become `named`. The export preserves the printed `size_mb` value. A nonempty MD5 field yields `has_checksum=yes`. This records whether a checksum was listed. The underlying files were never fetched or checked.

This inventory is a snapshot bundled with the CLI tests. Its counts and sizes describe that list only. Source project names, original IDs, file names, download links and individual checksum values are absent from the CSV.

## Synthetic samples

`samples.csv` contains 20 examples from the [fixture generator](https://github.com/AllTheBacteria/atb-cli/blob/cce6a82ac6b1a878cb3efb54aa760c74895cbfca/testdata/generate.py). They are synthetic. Their dates, countries and dataset frequencies say nothing about the distribution of real samples.

The export matched the [assembly fixture](https://raw.githubusercontent.com/AllTheBacteria/atb-cli/cce6a82ac6b1a878cb3efb54aa760c74895cbfca/testdata/fixtures/assembly.parquet) to the [ENA fixture](https://raw.githubusercontent.com/AllTheBacteria/atb-cli/cce6a82ac6b1a878cb3efb54aa760c74895cbfca/testdata/fixtures/ena_20250506.parquet) on the sample and run keys. All 20 rows matched one to one. It assigned `sample-01` through `sample-20` in assembly file order and retained only `dataset` from the first file and `country` and `collection_date` from the second. Dataset labels retain the fixture spelling. The source keys are omitted.

## Published summary

`study_counts.csv` preserves the three integer count columns in ATB's [Figure 1 data](https://github.com/AllTheBacteria/atb-paper/blob/98181f8429bddbb1bf98d3a70c1ce8651633f869/figure1/surveillance_counts.csv). The 20 group labels were replaced with ordinal IDs in file order and the headers were lowercased. A row is a group, not an individual observation. The totals only describe this figure. Its coverage cannot be inferred from the release table.

## Simulated releases

The [ATB status table](https://github.com/AllTheBacteria/AllTheBacteria/blob/d6fc56cc2c20a7e18268806d1ac5ec58dcafc9d1/docs/overview.rst#L20-L33) and [release history](https://github.com/AllTheBacteria/AllTheBacteria/blob/d6fc56cc2c20a7e18268806d1ac5ec58dcafc9d1/docs/release_history.rst#L237-L244) give 1,932,812 assemblies for release 0.2 and an additional 507,565 in August 2024. A narrative paragraph in the overview differs by one. The pilot uses the table and release history, which agree. These counts describe assemblies. The number of successful annotations can differ.

Only the row counts come from these releases. The optional scale test generates all identifiers, labels, dates and revisions locally. It uses two full snapshots, with the increment included in the second one.

## SHA-256 digests

Hashes cover the exact input bytes and the three UTF-8 CSVs with LF line endings.

| File | SHA-256 |
| --- | --- |
| Source `atb_agc_files.tsv` | `9348871d54609c739906d25b9352d7d164a063bd8d9b84fa5bd4400dd17cc6f7` |
| Source `assembly.parquet` | `0186587a10e0deb3a2d6b476a2d51c6fc9f84093dfa9f51cf15d2a47a999dcc2` |
| Source `ena_20250506.parquet` | `b7d7c313ea930cfdb43670a3128a11c4aac229f855b12f3fce032717f86a6c0b` |
| Export `inventory.csv` | `8834f3bc7702c9e896df30b9a248474301447d108fb31ec27ee10004d1bc9a25` |
| Export `samples.csv` | `1a1698a6721d6e8cd44e3ef28a6bc8091300858f68505b559622f6fa4cc875ab` |
| Source `surveillance_counts.csv` | `859f3af1d825a9f51674ff33b52bb56ab98415c63aab5451fbf276bfc7da10df` |
| Export `study_counts.csv` | `f20a74faef48281fee1e94786af467e610d975b6f17b7862dd1a009952d19f2b` |

## Upstream licenses

The [CLI](https://github.com/AllTheBacteria/atb-cli/blob/cce6a82ac6b1a878cb3efb54aa760c74895cbfca/LICENSE) and [paper](https://github.com/AllTheBacteria/atb-paper/blob/98181f8429bddbb1bf98d3a70c1ce8651633f869/LICENSE) use the same MIT terms. The first notice covers the inventory and synthetic fixture. The second covers the figure data.

```text
MIT License

Copyright (c) 2026 AMR Genomics Hackathon
Copyright (c) 2026 AllTheBacteria

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```
