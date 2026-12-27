# Data sources
Here we identify the source files for the studies and software tests in Part IV. We explain how we selected fields from the original records and under what terms readers can reuse the tables.

If someone else wanted to repeat your comparison, which file would they need? When you save a snapshot, our Python program for comparing metadata imports the file of comma-separated values (CSV) that you supply. To document its provenance, identify the original distribution and describe any changes you made to the file before importing it.

For AllTheBacteria (ATB), cite the study by [Hunt et al. (2024)](#ref-hunt-2024) and specify which export you used. If you worked with a preview of a European Nucleotide Archive (ENA) table, record the name and SHA-256 checksum of the original table and keep the release notes. In the chapter on downloading metadata we list the dated sources and specify which columns we include in a preview.

Follow an author–year citation to find the corresponding entry in the references at the end of the chapter. Where we could not verify the title of a paper, we describe its subject in square brackets. Use the publication identifier to distinguish that work from other papers about the same resource.
## Release membership and observation dates
The date on which you retrieved the metadata can be much later than the date on which a researcher collected the sample. Even if you know the exact date of retrieval, the researcher may have reported only the year or month of collection. A sequencing run may also appear in several versions of a table. You can check when the ATB authors updated their tables in the [metadata history](https://github.com/AllTheBacteria/ATB_website/blob/main/src/content/docs/docs/metadata_sqlite.md#L57-L88).
## Linked tables
For each table in the study of linked metadata, we recorded the source revision and SHA-256 checksum in the [plan for the import](https://github.com/leomrtns/microbial-catalogue/blob/main/experiments/linked-metadata.toml). The [report](https://github.com/leomrtns/microbial-catalogue/tree/main/experiments/linked-metadata) includes the checksums of both the inputs and the files we produced. At the time of the study we could obtain all six inputs without paying or registering. Whether we could also distribute copies depended on the terms for each source.

| Source | Files shared with the report |
| --- | --- |
| [Forde group ATB metadata](https://github.com/FordeGenomics/Metadata_AllTheBacteria/tree/0776371a03c1765caaa49e430f58771c755a2732/202408) | We include the assembly counts by quality and the file checksums. The terms for redistributing the two exports of individual records remain unclear. |
| [Genome Taxonomy Database (GTDB) R232 via MultiTax](https://github.com/pirovc/multitax/tree/5abbccd81a7b3f2d53e54999e28e7e438ca14e73/data/gtdb) | We named the four columns of the source table and saved them in Parquet format. We share that file and the counts by lineage under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) and include the MultiTax MIT notice. |
| [Minimum Information about a Tailoring Enzyme (MITE) 1.33](https://github.com/mite-standard/mite_data/tree/5efda2149582c700da6ce68b05282c428bbb7018/mite_data) | We share three tables under [CC0](https://creativecommons.org/publicdomain/zero/1.0/). These contain the status of each entry, the links to gene cluster records in MIBiG and the citations for those links. |

Before extracting the MITE tables, we used the [MITE importer](https://github.com/leomrtns/microbial-catalogue/blob/main/experiments/metadata_pilot/mite.py) to compare the checksums of three files with the values we had recorded. These files were the published list of entries, the index of links to MIBiG and the file specifying which edition of MIBiG the curators used. We kept retired entries as well as active ones. For every citation we saved the original identifier and a copy with any whitespace at either end removed.
## Test data provenance
For the software tests we prepared [three tables from ATB](https://github.com/leomrtns/microbial-catalogue/tree/main/experiments/example-data). We used the inventory of archive files, the published counts of isolates by study purpose and selected fields from a table of sample records. We numbered the rows of each table separately. Do not use those numbers to match records across tables. To test the links between tables, we used the MITE files from the published report.
### File inventory
The ATB developers distributed the [tab-separated inventory](https://raw.githubusercontent.com/AllTheBacteria/atb-cli/cce6a82ac6b1a878cb3efb54aa760c74895cbfca/testdata/atb_agc_files.tsv) with the tests for their command-line software. We kept all 1,268 rows in their original order in `inventory.csv` and assigned new identifiers starting at `file-0001`.

For each project we kept the label `unknown` where it occurred, changed `mixed_species` to `mixed` and grouped all other labels under `named`. We copied `size_mb` exactly as printed and set `has_checksum=yes` wherever the MD5 field contained a value.

We omitted project names, original identifiers, file names, download links and the checksum values for individual files. With this CSV we can check the contents of the inventory, but we cannot verify any of the archives it lists.
### Published summary
For `study_counts.csv` we copied the three columns of integer counts from the ATB authors’ [Figure 1 data](https://github.com/AllTheBacteria/atb-paper/blob/98181f8429bddbb1bf98d3a70c1ce8651633f869/figure1/surveillance_counts.csv). We converted the headings to lower case and replaced the 20 group labels with identifiers numbered in file order. Each row still refers to one species. The totals cover only the species in that figure.
### Date and quality fields
In `dated_records.csv` we kept the `hq_filter`, `country` and `collection_date` fields from all 2,004 rows of an [ATB paper supplement](https://github.com/AllTheBacteria/atb-paper/blob/98181f8429bddbb1bf98d3a70c1ce8651633f869/analysis/meningitis/WP_002226625.1.lexicmap.tsv.gz.perfect_match_samples.atb_meta.tsv). Each four-digit identifier is the row number in the original file, starting at `0001`.

The authors reported some dates as ranges, left some cells empty and wrote `Missing` in others. When we test the downloader, we check whether the software distinguishes an empty cell from a non-empty value outside the three recognised date formats (year alone, year and month, or a complete date).

In a separate test of how the software counts observations, we used the assembly quality flag to decide which records were eligible. For each eligible record we counted one observation if the date field contained a value and zero if it was empty. If the record was ineligible or its status was unavailable, the count had to remain unknown. This is a test of the counting rule. To find out whether GECCO processed an assembly for biosynthetic gene cluster prediction, we would need the separate GECCO status table.
### SHA-256 digests
We calculated a SHA-256 checksum for the exact bytes of each source file and each of the three CSVs that we saved. We used UTF-8 encoding and a single line feed (LF) at the end of each CSV line. If you change the line endings, the checksum will differ even when all the values are the same.

| File | SHA-256 |
| --- | --- |
| Source `atb_agc_files.tsv` | `9348871d54609c739906d25b9352d7d164a063bd8d9b84fa5bd4400dd17cc6f7` |
| Export `inventory.csv` | `8834f3bc7702c9e896df30b9a248474301447d108fb31ec27ee10004d1bc9a25` |
| Source `surveillance_counts.csv` | `859f3af1d825a9f51674ff33b52bb56ab98415c63aab5451fbf276bfc7da10df` |
| Export `study_counts.csv` | `f20a74faef48281fee1e94786af467e610d975b6f17b7862dd1a009952d19f2b` |
| Source `perfect_match_samples.atb_meta.tsv` | `c5a6e0acf47128055ba03d202d68ab457b3a473333690bf5e8156e63d6b2e4a0` |
| Export `dated_records.csv` | `f1a16fa15ae1065ce1757d44e4166b562bfacd369af334bf4813ef9f12fa8a49` |

## Upstream licences
We reproduced the PanGraph diagram in the chapter on pangenomes without altering the original from the [Neher Lab glossary](https://github.com/neherlab/pangraph/blob/c6c3c5df61743b0cd725d2024db6c6d1828fbb5b/docs/docs/glossary.md). The [documentation licence](https://github.com/neherlab/pangraph/blob/c6c3c5df61743b0cd725d2024db6c6d1828fbb5b/LICENSE) applies to that diagram.

The ATB authors distributed the [command-line software](https://github.com/AllTheBacteria/atb-cli/blob/cce6a82ac6b1a878cb3efb54aa760c74895cbfca/LICENSE) and [supplementary data](https://github.com/AllTheBacteria/atb-paper/blob/98181f8429bddbb1bf98d3a70c1ce8651633f869/LICENSE) under the same MIT terms. The first copyright notice below applies to the ATB inventory. The second covers the ATB figure and supplementary data, and the third covers the PanGraph diagram.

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
