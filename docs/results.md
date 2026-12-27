# Empirical studies
A single assembly may disappear from a comparison when we require a recorded country. The same assembly may contribute several rows when we join it to a table of observations. The first study examines how missing information changes a comparison between years. The second asks what we can count after linking records. A final example uses published group totals to examine the representation of surveillance studies.

Each example includes instructions for reproducing the calculations. The [study directory](https://github.com/leomrtns/microbial-catalogue/tree/main/studies) lists the input plans, queries and archived outputs. The following command checks the shared files offline from the repository root with the pilot environment active.

```sh
# Reconcile the published counts and rerun the queries for the open tables.
python studies/check.py
```

Both reports record Python 3.12.14 and DuckDB 1.5.6. Matching a published summary answers a narrower question than comparing every imported value with its source. The latter requires the original exports.
## Cumulative ATB metadata
The combined AllTheBacteria (ATB) export contains more assemblies from samples collected in 2021 than in 2020. Requiring a recorded country reverses the order. To understand the reversal, we need to know which records went into the export and which were eligible for each count.
### Release membership
[Hunt et al. (2024, preprint)](#ref-hunt-2024) describe the collection. The [AllTheBacteria release and analysis tables](https://github.com/AllTheBacteria/ATB_website/blob/fbafcd83708512df6c1d778021ec02a3d6c11bf7/src/content/docs/docs/overview.md) distinguish new assemblies from analyses available for those assemblies. The following figures refer to the bacterial collection in the status table of 9 April 2026. Its accompanying prose gives one more assembly for the August increment. The table agrees with the total in the Forde group’s export.

| Batch | Assemblies added | Cumulative assemblies | Annotation listed |
| --- | ---: | ---: | --- |
| r0.2 | 1,932,812 | 1,932,812 | Yes |
| 2024-08 | 507,565 | 2,440,377 | Yes |
| 2025-05 | 322,920 | 2,763,297 | No |

The two Bakta archives available to the project cover **r0.2 plus 2024-08**. The study uses metadata only. It does not depend on access to these archives. Individual annotation attempts can fail, so the status of each assembly still matters. For May 2025, the cited table confirms assembly availability and leaves annotation pending. Keep missing annotation distinct from observed absence whenever reporting the frequency of a family.

The May increment also changed the criteria for assigning species. An older sample can lose its species label while its assembly remains in the collection.
### Country and collection year in ATB
The complete compressed table `202408/output/atb202408_metadata.tsv.gz` from the [Forde group’s December 2026 deposit](https://github.com/FordeGenomics/Metadata_AllTheBacteria/tree/0776371a03c1765caaa49e430f58771c755a2732) covers the first two batches. We included all assemblies, irrespective of the authors’ quality flag. Each assembly identifier occurred once. In this table a literal `NA` denotes missing information. A count of nulls in the imported table alone would understate missingness.

| Country recorded | Year recorded | Rows | Percentage of all rows |
| --- | --- | ---: | ---: |
| Yes | Yes | 1,381,588 | 56.61% |
| Yes | No | 360,086 | 14.76% |
| No | Yes | 70,390 | 2.88% |
| No | No | 628,313 | 25.75% |
| Total | | 2,440,377 | 100.00% |

Country was recorded for 1,741,674 assemblies (71.37%) and year for 1,451,978 (59.50%). Requiring both would exclude 1,058,789 assemblies. The two omissions are closely associated. A year was recorded for 79.33% of assemblies with a known country, compared with 10.07% of those without.

<figure class="comparison">
<figcaption>ATB assemblies with a recorded year, by availability of country</figcaption>
<div style="--share: 79.325%"><span>Country recorded</span> <strong>79.33%</strong></div>
<div style="--share: 10.074%"><span>Country missing</span> <strong>10.07%</strong></div>
</figure>

The denominators are 1,741,674 and 698,703 assemblies respectively. A study that reports neither field for any of its samples could account for many omissions at once. The study accession therefore matters when comparing the geographical coverage of different years.
### Country coverage by collection year
The [annual counts](https://github.com/leomrtns/microbial-catalogue/blob/main/results/atb-202408/coverage_by_year.csv) give the number of assemblies for which a country was recorded among all those assigned to each collection year. The years on either side of the 2020 study selection illustrate the effect of requiring a recorded country.

| Collection year | Assemblies | Country recorded | Country missing | Percentage with country |
| --- | ---: | ---: | ---: | ---: |
| 2019 | 154,847 | 152,131 | 2,716 | 98.25% |
| 2020 | 102,575 | 98,169 | 4,406 | 95.70% |
| 2021 | 104,699 | 92,951 | 11,748 | 88.78% |

In 2021 there were 2,124 more dated assemblies than in 2020, but 7,342 more lacked a country. A comparison requiring a country would therefore include 5,218 fewer assemblies from 2021. Even the direction of the difference depends on the selection rule.

<figure class="comparison">
<figcaption>Percentage of assemblies missing a country within each collection year</figcaption>
<div style="--share: 1.754%"><span>2019</span> <strong>1.75%</strong></div>
<div style="--share: 4.295%"><span>2020</span> <strong>4.30%</strong></div>
<div style="--share: 11.221%"><span>2021</span> <strong>11.22%</strong></div>
</figure>

These percentages describe reporting within the deposited collection. They tell us little about the number of independent sampling events in each year. In a clinical study, several isolates may come from one person. A surveillance programme can contribute many assemblies with the same reporting conventions. The composition of the ATB collection matters even when every record has both fields.
### Reproducibility of the ATB study
The [ATB report](https://github.com/leomrtns/microbial-catalogue/tree/main/results/atb-202408) contains aggregates and queries. The cited revision of the Forde group’s export has no explicit licence for redistribution, so neither the full table nor the individual records in the study extract are included.

| File | What can be checked |
| --- | --- |
| `coverage.csv` | Joint distribution of the two fields, including assemblies missing both |
| `coverage_by_year.csv` and `coverage_by_year.sql` | Annual denominators and the 988,399 assemblies without a recorded year |
| `selection.sql` | The rule for including the 2020 records with a country |
| `initial.json` and `restart.json` | The first run built one partition. The second reused it without publishing a new manifest. |
| `outputs.json` | Source and software revisions, SHA-256 digests, file sizes and distinct ID counts |

To rebuild the local tables, use the [ATB plan](https://github.com/leomrtns/microbial-catalogue/blob/main/pilot/atb.toml) and the [instructions for importing the published metadata](https://github.com/leomrtns/microbial-catalogue/blob/main/docs/catalogue.md#run-with-the-published-metadata) and saving a study view in Part III. Run the saved SQL against the `records` relation. The original report used [pilot revision 6c33c9f](https://github.com/leomrtns/microbial-catalogue/tree/6c33c9fb7bbeaf20f86fe8df9dfe3827ac3e9054). A fresh import produced the same full Parquet file byte for byte. All six fields in every row matched the compressed TSV. The saved extract and the selection query agreed in both directions, including multiplicities. The following checks separate what can be recovered locally from what requires the original source.
#### Check the comparison offline
The [summary query](https://github.com/leomrtns/microbial-catalogue/blob/main/results/atb-202408/coverage_by_year.sql) counts both nulls and the literal `NA` as missing countries. It retains a separate row for assemblies without a collection year. Run the following Python example from the repository root. It reads only the published aggregate table.

```python
import csv
from pathlib import Path

# Keep the undated group for the total across the two releases.
path = Path("results/atb-202408/coverage_by_year.csv")
with path.open(encoding="utf-8", newline="") as stream:
    counts = {}
    for row in csv.DictReader(stream):
        total = int(row["assemblies"])
        known = int(row["country_recorded"])
        assert known + int(row["country_missing"]) == total
        counts[row["collection_year"]] = total, known

# Within a year, the denominator includes assemblies with no country.
for year in ("2019", "2020", "2021"):
    total, known = counts[year]
    print(year, total, known, f"{known / total:.2%}")

# Check the overall selection, including assemblies without a year.
print(sum(total for total, known in counts.values()), counts["NA"][0])
```

The last line gives the total and the size of the undated group. Excluding the latter before calculating overall coverage would answer a different question. The joint distribution of country and year shows how strongly the two omissions are associated.
#### Reproducing the counts
For an independent check without the pilot software, this Python example downloads the Forde group’s 12.1 MB table. The address consists of the public GitHub repository, the revision used for the table above and the path to the complete file. The SHA-256 digest identifies that copy.

Following the authors’ [curation notes](https://github.com/FordeGenomics/Metadata_AllTheBacteria/blob/0776371a03c1765caaa49e430f58771c755a2732/202408/atb_metadata.ipynb), we treat empty fields and `NA` as missing. In this file all missing values were `NA` and all recorded years had four digits. The pair `present` records whether country and year are available, in that order. Each combination corresponds to one row of the table.

```python
import csv, gzip, hashlib, io
from collections import Counter
from urllib.request import urlopen

# Combine the repository, the fixed snapshot and the path to the complete table.
repository = "https://raw.githubusercontent.com/FordeGenomics/Metadata_AllTheBacteria"
revision = "0776371a03c1765caaa49e430f58771c755a2732"
url = f"{repository}/{revision}/202408/output/atb202408_metadata.tsv.gz"
with urlopen(url, timeout=60) as response:
    # Read at most one byte beyond the known size to detect a larger response.
    data = response.read(12_121_411 + 1)
# Check the compressed file before counting its rows.
expected = "d0536b2fa27b313d1198c9ce8bc039ec159de0da2089e69d3aa13375086b29df"
if hashlib.sha256(data).hexdigest() != expected:
    raise ValueError("Unexpected version or incomplete transfer")

# Read tab-separated fields from the compressed file, one row at a time.
counts = Counter()
with gzip.open(io.BytesIO(data), "rt", encoding="utf-8", newline="") as stream:
    for row in csv.DictReader(stream, delimiter="\t"):
        # Empty fields and NA denote missing observations in this table.
        present = tuple(row[key].strip() not in {"", "NA"} for key in ("country", "year"))
        counts[present] += 1
# Each percentage uses all assemblies as its denominator.
total = sum(counts.values())
print("Country  Year  Rows  Share")
for (country, year), n in sorted(counts.items(), reverse=True):
    print(country, year, f"{n:,}", f"{n/total:.2%}")
```
## Linked metadata
The number of rows read during an audit can be much larger than the number of assemblies in a collection. A quality subset repeats some assemblies, a taxonomic classification uses a different identifier system and a citation refers to an association. We distinguish these units before interpreting the counts.

| Table | Rows | Observation |
| --- | ---: | --- |
| `records` | 2,440,377 | One ATB assembly from r0.2 or the August 2024 increment |
| `atb_hq` | 2,346,079 | One assembly in the Forde group’s separate high-quality export |
| `gtdb_r232` | 901,341 | One shortened genome accession with its classification |
| `mite_entries` | 563 | One MITE accession and its status |
| `mibig_links` | 357 | One published MITE and MIBiG accession pair |
| `link_references` | 529 | One citation attached to an accession pair |

For ATB, the high-quality export matched the records marked `T` in all six fields. The remaining 94,298 assemblies stayed in the catalogue. Both tables come from the same authors, so agreement checks consistency within their release.
### Taxonomic representation
[Parks et al. (2022)](#ref-parks-2022) describe the Genome Taxonomy Database (GTDB). The local copy retains all four MultiTax fields. In MultiTax’s distribution of release R232, the shortened assembly accessions cannot be matched to ATB sample identifiers without a separate mapping.

The GTDB table included 878,998 bacterial and 22,343 archaeal records. Each of the 199,923 full taxonomic lineages had one designated representative. Of these lineages, 139,297 contained only one accession and 40,138 included more than one NCBI taxon identifier. The latter accounted for 690,486 accessions. The NCBI identifier can refer to a more specific taxon. We would lose those distinctions by storing only the identifier of the GTDB representative.
### What a link counts
In the Minimum Information about a Tailoring Enzyme (MITE) database described by [Rutz et al. (2026)](#ref-rutz-2026), curators link enzyme entries to records of characterised biosynthetic gene clusters in MIBiG. This study uses MITE 1.33 and its references to MIBiG 4.0.1. One accession pair may have several citations. One citation may support several pairs. The following example reads the [shared projections](sources.md#linked-tables) from the repository root with Python. It requires no downloads.

```python
import csv
from pathlib import Path

# Keep both identifiers so that each citation resolves to one association.
folder = Path("results/linked-metadata")

def pairs(filename):
    with (folder / filename).open(encoding="utf-8", newline="") as stream:
        return [(r["mibig_id"], r["mite_id"]) for r in csv.DictReader(stream)]

links = pairs("mibig_links.csv")
citations = pairs("link_references.csv")
# Check uniqueness in the parent and membership of every cited pair.
assert len(set(links)) == len(links)
assert set(citations) <= set(links)
print(len(citations), len(set(citations)), len({key for key, _ in links}))
```

The three counts refer to citations, distinct pairs with citations and distinct MIBiG accessions in the full list of pairs. Every recorded pair had at least one citation in this edition. The 357 pairs involved **172 MIBiG accessions**. The 348 linked active entries referred to 169 clusters and the nine linked retired entries to eight. Five clusters appeared in both groups. A count based on pairs alone would omit 206 MITE entries with no recorded link. To retain these entries we need the separate inventory of MITE identifiers.

Among 529 citation rows, 314 distinct source strings reduced to 313 after removing surrounding whitespace and 308 after also ignoring case. These are counts of identifier strings. Each original spelling remains available for inspection.
### Reproducibility of the linked study
The [linked report](https://github.com/leomrtns/microbial-catalogue/tree/main/results/linked-metadata) includes the GTDB Parquet file, the three MITE projections and the aggregate results. The [licence inventory](sources.md#linked-tables) identifies what may be redistributed. The [summary queries](https://github.com/leomrtns/microbial-catalogue/tree/main/pilot/sql) give the definitions of the groups and their denominators. The GTDB and MITE summaries can be recalculated from the repository alone. Checking the quality subset against each ATB assembly requires both Forde exports.

The [reproduction command](https://github.com/leomrtns/microbial-catalogue/tree/main/results/linked-metadata#reproduction) downloads missing inputs and writes a separate report. The original study used [pilot revision 0510cf0](https://github.com/leomrtns/microbial-catalogue/tree/0510cf0a4dabf3091c2d1af55b8f198f2cac7149) and the input checksums in `pilot/expanded.toml`. The [audit](https://github.com/leomrtns/microbial-catalogue/blob/main/results/linked-metadata/audit.json) covers 5,689,246 rows across the six tables. Every field matched its delimited input in file order. For MITE those inputs were the three CSV projections. The counts were also checked independently against the underlying MITE records.

The first run built all six partitions. The restart reused them and left the published manifest unchanged. A clean build produced the same report files byte for byte with DuckDB 1.5.6.
## What has been checked
The two studies concern metadata and published cross-references. The checks do not cover the original GECCO files or establish links between predicted biosynthetic regions and ATB loci. The historical European Nucleotide Archive (ENA) downloads remain unverified.
### Scope of testing
The restart and overlap tests use excerpts from the archive inventory as administrative records in temporary directories. The file registration test uses the inventory itself to check byte counts and checksums. We have yet to test a real PanMAN archive, a May 2025 metadata increment or a USB hard drive.

The snapshot tests check that a CSV to Parquet round trip preserves the counts in two published reference tables. The download and missingness tests use published ATB dates and quality flags. The relationship tests use the MITE accession pairs and their references. Those checks cover file handling and aggregation. They cannot verify the schema of a downloaded ENA table.

Tests for interrupted transfers, missing fields and invalid IDs run in temporary directories. The software never loads data from the test suite.
### Representation of surveillance studies
In 2026 the ATB authors published [counts by study purpose](https://github.com/AllTheBacteria/atb-paper/tree/98181f8429bddbb1bf98d3a70c1ce8651633f869/figure1) in a public repository under the [MIT licence](https://github.com/AllTheBacteria/atb-paper/blob/98181f8429bddbb1bf98d3a70c1ce8651633f869/LICENSE). We summed the three columns of counts across the 20 species shown in their Figure 1. Of 2,081,918 observations, 974,978 were labelled surveillance, 589,437 research and 517,503 unknown.

A single species accounts for 524,795 of the surveillance observations (53.83%). Its gene frequencies would therefore weigh heavily in a pooled estimate for these 20 species. The published counts describe groups of isolates. Linking individual ATB records to clinical observations requires separate information, as illustrated by CABBAGE.
#### Reproducing the study totals
The [local projection](https://github.com/leomrtns/microbial-catalogue/blob/main/tests/data/study_counts.csv) preserves the three counts for each species under a group identifier. We can verify the concentration of observations without knowing the species names. Run this example from the repository root.

```python
import csv
from pathlib import Path

with Path("tests/data/study_counts.csv").open(encoding="utf-8", newline="") as source:
    groups = list(csv.DictReader(source))

# The denominator for the largest share is the surveillance column alone.
surveillance = [int(row["surveillance"]) for row in groups]
totals = [sum(int(row[field]) for row in groups)
          for field in ("surveillance", "research", "unknown")]
print(len(groups), sum(totals), totals)
print(max(surveillance), f"{max(surveillance) / sum(surveillance):.2%}")
```
### Computational benchmarks
The two published runs answer a question about repeated work. The first built the partitions and the second reused them. We checked that the manifest stayed unchanged. These observations establish what the software reused. They do not give a speed-up factor, since we did not measure the time spent reading and hashing the inputs on the target disk.

A comparison on the laptop would need separate measurements for the initial import, an unchanged restart and the addition of a release. For each, the source and output sizes would put the elapsed time in context. Peak memory and temporary disk use would establish whether enough space remained for a study extract. We have no such measurements for the external drive.
## Recognise older outputs
Old versions of the software offered a demonstration. Its sample records and performance reports are unsuitable for research. Keep those outputs out of your analysis.

The importer rejects the original demonstration CSVs by SHA-256 digest. Comparison also rejects snapshots whose manifests identify those inputs, even if you renamed the directories. This check cannot identify arbitrary edits or prove that any other file is genuine.

For a new pilot, keep the original export and its provenance. Compare field values and missingness against the source before interpreting the result.
## References
<a id="ref-hunt-2024"></a>Hunt et al. (2024). [AllTheBacteria, bacterial isolate genomes from public sequencing archives]. *bioRxiv, preprint*. [doi:10.1101/2024.03.08.584059](https://doi.org/10.1101/2024.03.08.584059)

<a id="ref-parks-2022"></a>Parks et al. (2022). GTDB: an ongoing census of bacterial and archaeal diversity through a phylogenetically consistent, rank normalized and complete genome-based taxonomy. *Nucleic Acids Research*. [doi:10.1093/nar/gkab776](https://doi.org/10.1093/nar/gkab776)

<a id="ref-rutz-2026"></a>Rutz et al. (2026). [Minimum Information about a Tailoring Enzyme (MITE)]. *Nucleic Acids Research*. [doi:10.1093/nar/gkaf969](https://doi.org/10.1093/nar/gkaf969)
