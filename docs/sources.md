# Data sources
The provenance of a table includes the original distribution and each change made before import. The pilot uses the CSV that you supply. For a collection such as AllTheBacteria, cite the study by [Hunt et al. (2024)](#ref-hunt-2024) and identify the particular export. For an ENA preview, keep the original table name, its SHA-256 digest and the release notes. The chapter on downloading metadata lists the dated sources and the columns included in a preview.

In each chapter the author and year lead to a bibliographic entry. A description in square brackets identifies the subject of a paper when its exact title has not been verified. The publication identifier distinguishes the work from other accounts of the same resource.
## Release membership and observation dates
The source table date records when the metadata were retrieved. A collection date describes the observation itself and may have only year or month precision. Different snapshots can describe the same run. See ATB's [metadata history](https://github.com/AllTheBacteria/ATB_website/blob/main/src/content/docs/docs/metadata_sqlite.md#L57-L88).
## Linked tables
The [expanded plan](https://github.com/leomrtns/microbial-catalogue/blob/main/pilot/expanded.toml) records the revision and digest for each imported table. The [report](https://github.com/leomrtns/microbial-catalogue/tree/main/results/linked-metadata) includes the source and output digests. Access to the six original input files required neither payment nor registration at the time of the study. The right to redistribute each file depends on its own terms.

| Source | Files shared with the report |
| --- | --- |
| [Forde group ATB metadata](https://github.com/FordeGenomics/Metadata_AllTheBacteria/tree/0776371a03c1765caaa49e430f58771c755a2732/202408) | Quality counts and checksums. Redistribution terms for the two individual-level exports remain unclear. |
| [GTDB R232 via MultiTax](https://github.com/pirovc/multitax/tree/5abbccd81a7b3f2d53e54999e28e7e438ca14e73/data/gtdb) | The four source columns in a named Parquet table and the lineage counts under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The report includes the MultiTax MIT notice. |
| [MITE 1.33](https://github.com/mite-standard/mite_data/tree/5efda2149582c700da6ce68b05282c428bbb7018/mite_data) | [CC0](https://creativecommons.org/publicdomain/zero/1.0/) projections of entry status, MIBiG cross-references and citations. |

The [MITE importer](https://github.com/leomrtns/microbial-catalogue/blob/main/pilot/mite.py) checks the published entry summary, the cross-reference index and the declaration of the MIBiG reference edition. It retains retired entries and records both the source citation and the identifier after trimming surrounding whitespace.
## Test data provenance
The [three ATB reference tables](https://github.com/leomrtns/microbial-catalogue/tree/main/tests/data) belong to the software tests. They contain an archive inventory, published aggregate counts and a projection of reported dates. Their ordinal identifiers are local to each table. The linked table tests read the published MITE projections directly from the report.
### File inventory
`inventory.csv` contains all 1,268 rows of the published [inventory TSV](https://raw.githubusercontent.com/AllTheBacteria/atb-cli/cce6a82ac6b1a878cb3efb54aa760c74895cbfca/testdata/atb_agc_files.tsv) in source order. Each row has a new ordinal ID starting at `file-0001`. The source project label `unknown` stays `unknown`, `mixed_species` becomes `mixed`, and all other labels become `named`. The export preserves the printed `size_mb` value. A nonempty MD5 field yields `has_checksum=yes`. The checks concern the inventory itself.

The ATB developers distributed this inventory with the CLI tests. Source project names, original IDs, file names, download links and individual checksum values are absent from the CSV.
### Published summary
`study_counts.csv` preserves the three integer count columns in ATB's [Figure 1 data](https://github.com/AllTheBacteria/atb-paper/blob/98181f8429bddbb1bf98d3a70c1ce8651633f869/figure1/surveillance_counts.csv). The 20 group labels were replaced with ordinal IDs in file order and the headers were lowercased. Each row summarises a group. The totals refer to the species included in that figure.
### Date and quality fields
`dated_records.csv` preserves the `hq_filter`, `country` and `collection_date` fields in all 2,004 rows of an [ATB paper supplement](https://github.com/AllTheBacteria/atb-paper/blob/98181f8429bddbb1bf98d3a70c1ce8651633f869/analysis/meningitis/WP_002226625.1.lexicmap.tsv.gz.perfect_match_samples.atb_meta.tsv). The four-digit identifier gives the original row number, starting at 0001. The table contains date ranges, empty fields and the literal string `Missing`. The download tests check the distinction between an empty cell and a nonempty value that falls outside the three recognised date formats.

For the counting tests the quality flag determines eligibility and the date field supplies an observation. The tests check that a recorded zero differs from an unavailable result. These flags concern assembly quality. The GECCO processing status has a separate source.
### SHA-256 digests
Hashes cover the exact input bytes and the three UTF-8 CSVs with LF line endings.

| File | SHA-256 |
| --- | --- |
| Source `atb_agc_files.tsv` | `9348871d54609c739906d25b9352d7d164a063bd8d9b84fa5bd4400dd17cc6f7` |
| Export `inventory.csv` | `8834f3bc7702c9e896df30b9a248474301447d108fb31ec27ee10004d1bc9a25` |
| Source `surveillance_counts.csv` | `859f3af1d825a9f51674ff33b52bb56ab98415c63aab5451fbf276bfc7da10df` |
| Export `study_counts.csv` | `f20a74faef48281fee1e94786af467e610d975b6f17b7862dd1a009952d19f2b` |
| Source `perfect_match_samples.atb_meta.tsv` | `c5a6e0acf47128055ba03d202d68ab457b3a473333690bf5e8156e63d6b2e4a0` |
| Export `dated_records.csv` | `f1a16fa15ae1065ce1757d44e4166b562bfacd369af334bf4813ef9f12fa8a49` |

## Upstream licences
The PanGraph diagram in the chapter on pangenomes is reproduced unchanged from the [Neher Lab glossary](https://github.com/neherlab/pangraph/blob/c6c3c5df61743b0cd725d2024db6c6d1828fbb5b/docs/docs/glossary.md) under the [documentation licence](https://github.com/neherlab/pangraph/blob/c6c3c5df61743b0cd725d2024db6c6d1828fbb5b/LICENSE).

The [CLI](https://github.com/AllTheBacteria/atb-cli/blob/cce6a82ac6b1a878cb3efb54aa760c74895cbfca/LICENSE) and [supplementary data](https://github.com/AllTheBacteria/atb-paper/blob/98181f8429bddbb1bf98d3a70c1ce8651633f869/LICENSE) use the same MIT terms. The three notices below cover the ATB inventory, the ATB figure and supplementary data and the PanGraph diagram respectively.

```text
MIT License

Copyright (c) 2026 AMR Genomics Hackathon
Copyright (c) 2026 AllTheBacteria
© 2022 Neher Lab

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
## References
<a id="ref-hunt-2024"></a>Hunt et al. (2024). [AllTheBacteria, bacterial isolate genomes from public sequencing archives]. *bioRxiv, preprint*. [doi:10.1101/2024.03.08.584059](https://doi.org/10.1101/2024.03.08.584059)
