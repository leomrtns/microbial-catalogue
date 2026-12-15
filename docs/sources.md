# Data sources
The pilot uses the CSV that you supply. For an ENA preview, keep the original table name, its SHA-256 digest and the release notes. The [download guide](download.md) lists the dated sources and the columns included in a preview.
## Release membership and observation dates
The source table date records when the metadata were retrieved. A collection date describes the observation itself and may have only year or month precision. Different snapshots can describe the same run. See ATB's [metadata history](https://github.com/AllTheBacteria/ATB_website/blob/main/src/content/docs/docs/metadata_sqlite.md#L57-L88).
## Test data provenance
The [two reference tables](https://github.com/leomrtns/microbial-catalogue/tree/main/tests/data) belong to the software tests. One records archive inventory entries and the other published aggregate counts. Each table has its own row identifiers.
## File inventory
`inventory.csv` contains all 1,268 rows of the published [inventory TSV](https://raw.githubusercontent.com/AllTheBacteria/atb-cli/cce6a82ac6b1a878cb3efb54aa760c74895cbfca/testdata/atb_agc_files.tsv) in source order. Each row has a new ordinal ID starting at `file-0001`. The source project label `unknown` stays `unknown`, `mixed_species` becomes `mixed`, and all other labels become `named`. The export preserves the printed `size_mb` value. A nonempty MD5 field yields `has_checksum=yes`. The checks concern the inventory itself.

The ATB developers distributed this inventory with the CLI tests. Source project names, original IDs, file names, download links and individual checksum values are absent from the CSV.
## Published summary
`study_counts.csv` preserves the three integer count columns in ATB's [Figure 1 data](https://github.com/AllTheBacteria/atb-paper/blob/98181f8429bddbb1bf98d3a70c1ce8651633f869/figure1/surveillance_counts.csv). The 20 group labels were replaced with ordinal IDs in file order and the headers were lowercased. Each row summarises a group. The totals refer to the species included in that figure.
## SHA-256 digests
Hashes cover the exact input bytes and the two UTF-8 CSVs with LF line endings.

| File | SHA-256 |
| --- | --- |
| Source `atb_agc_files.tsv` | `9348871d54609c739906d25b9352d7d164a063bd8d9b84fa5bd4400dd17cc6f7` |
| Export `inventory.csv` | `8834f3bc7702c9e896df30b9a248474301447d108fb31ec27ee10004d1bc9a25` |
| Source `surveillance_counts.csv` | `859f3af1d825a9f51674ff33b52bb56ab98415c63aab5451fbf276bfc7da10df` |
| Export `study_counts.csv` | `f20a74faef48281fee1e94786af467e610d975b6f17b7862dd1a009952d19f2b` |
## Upstream licences
The [PanGraph diagram](families.md#other-representations) is reproduced unchanged from the [Neher Lab glossary](https://github.com/neherlab/pangraph/blob/c6c3c5df61743b0cd725d2024db6c6d1828fbb5b/docs/docs/glossary.md) under the [documentation licence](https://github.com/neherlab/pangraph/blob/c6c3c5df61743b0cd725d2024db6c6d1828fbb5b/LICENSE).

The [CLI](https://github.com/AllTheBacteria/atb-cli/blob/cce6a82ac6b1a878cb3efb54aa760c74895cbfca/LICENSE) and [paper](https://github.com/AllTheBacteria/atb-paper/blob/98181f8429bddbb1bf98d3a70c1ce8651633f869/LICENSE) use the same MIT terms. The three notices below cover the ATB inventory, the ATB figure data and the PanGraph diagram respectively.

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
