# Empirical studies
In this chapter we report three studies of how researchers’ choices affect counts of microbial records. You can compare the results below with the archived tables. To repeat a study from the original records, follow the instructions in its reproducibility section.

In AllTheBacteria (ATB), are there more assemblies from samples collected in 2020 or from samples collected in 2021? We counted assemblies by year of collection twice. First we included every assembly for which the year was known. Then we repeated the count for those for which we also knew the country of collection. The answer depended on which records we included.

In a second study we examined how records in different tables relate to one another. Some assemblies appear in two files because the authors published a separate list of those that passed a quality check. We also found cases where a single pair of database entries occurs on several rows because the curators cited several papers for the same association.

Finally, we used published counts of isolates from surveillance studies to ask how much a single species could influence an estimate of gene frequency across species.

You can find the input specifications, queries and archived results for each example in the [study directory](https://github.com/leomrtns/microbial-catalogue/tree/main/experiments). We explain below how to repeat each calculation. To check the files in the repository offline, activate the [Python environment for the metadata pilot](quickstart.md#install) and run this command from the repository root.

```sh
# Reconcile the published counts and rerun the queries for the open tables.
python experiments/check.py
```

For the ATB comparison and the study of linked metadata we used Python 3.12.14 and DuckDB 1.5.6. With the files in the repository you can check whether the published totals agree with one another. Where we also supply the individual records, you can repeat the calculations. To check every imported value against the original, you will need the source files.
## Cumulative ATB metadata
In the combined ATB export, we counted more assemblies from samples collected in 2021 than in 2020. When we restricted the comparison to assemblies with a recorded country, we counted more from 2020. To understand why this happened, we first need to know which assemblies we counted.
### Release membership
[Hunt et al. (2024, preprint)](#ref-hunt-2024) describe how the ATB team assembled the collection. In the [AllTheBacteria release and analysis tables](https://github.com/AllTheBacteria/ATB_website/blob/fbafcd83708512df6c1d778021ec02a3d6c11bf7/src/content/docs/docs/overview.md) the authors list the assemblies added in each release and indicate which analyses they have published for that batch. We used their status table of 9 April 2026 for the bacterial collection. In the accompanying text the authors report one additional assembly for August 2024. We used the number in their table because the cumulative total for August then agrees with the number of records in the Forde group’s export.

| Batch | Assemblies added | Cumulative assemblies | Annotation listed |
| --- | ---: | ---: | --- |
| r0.2 | 1,932,812 | 1,932,812 | Yes |
| 2024-08 | 507,565 | 2,440,377 | Yes |
| 2025-05 | 322,920 | 2,763,297 | No |

We used only the metadata for this comparison. You can repeat it without the two archives of Bakta annotations available to the project. Those archives cover **r0.2 plus 2024-08**. In the status table, the authors list the assemblies for May 2025 as available and the annotations as pending.

Even in a batch for which the authors have published annotations, individual attempts to annotate an assembly can fail. If you want to estimate the frequency of a gene family, check whether each assembly was successfully annotated. If annotation failed, you cannot infer that the family was absent.

In May 2025 the ATB authors also changed the criteria for assigning species. Under the revised criteria, a sample from an earlier release may no longer have a species name even though its assembly is still in the collection.
### Country and collection year in ATB
We used the complete compressed table `202408/output/atb202408_metadata.tsv.gz` from the [Forde group’s December 2026 deposit](https://github.com/FordeGenomics/Metadata_AllTheBacteria/tree/0776371a03c1765caaa49e430f58771c755a2732). The authors had already combined the first two batches in this file. We counted every assembly, including those that failed the authors’ quality check. Each assembly identifier occurred only once.

In this export the authors used the text `NA` for missing values. A database treats that text as a value unless we specify otherwise. If we counted only empty cells imported as nulls, we would underestimate the number of missing observations.

| Country recorded | Year recorded | Rows | Percentage of all rows |
| --- | --- | ---: | ---: |
| Yes | Yes | 1,381,588 | 56.61% |
| Yes | No | 360,086 | 14.76% |
| No | Yes | 70,390 | 2.88% |
| No | No | 628,313 | 25.75% |
| Total | | 2,440,377 | 100.00% |

The authors reported a country for 1,741,674 assemblies (71.37% of the total) and a collection year for 1,451,978 (59.50%). If we required both, we would exclude 1,058,789 assemblies.

Where the authors reported a country, they also reported the year for 79.33% of assemblies. Where they omitted the country, they reported the year for only 10.07% of assemblies.

<figure class="comparison">
<figcaption>Percentage of assemblies with a recorded collection year in each group</figcaption>
<div style="--share: 79.325%"><span>Country recorded</span> <strong>79.33%</strong></div>
<div style="--share: 10.074%"><span>Country missing</span> <strong>10.07%</strong></div>
</figure>

For the first percentage we divided by the 1,741,674 assemblies with a recorded country. For the second we divided by the 698,703 without one.

Why might the two omissions occur together? If the investigators in one large study reported neither field for any sample, many records would lack both for the same reason. When comparing geographical coverage between years, we would therefore want to know which records came from the same study. Where available, we can use the study accession to identify those records.
### Country coverage by collection year
For the [annual counts](https://github.com/leomrtns/microbial-catalogue/blob/main/experiments/atb-202408/coverage_by_year.csv), we grouped the assemblies by the year in which the sample was collected. Within each year we calculated the percentage with a recorded country. We chose 2020 for the study extract and included the adjacent years here to see whether the proportion varied.

| Collection year | Assemblies | Country recorded | Country missing | Percentage with country |
| --- | ---: | ---: | ---: | ---: |
| 2019 | 154,847 | 152,131 | 2,716 | 98.25% |
| 2020 | 102,575 | 98,169 | 4,406 | 95.70% |
| 2021 | 104,699 | 92,951 | 11,748 | 88.78% |

We counted 2,124 more assemblies from samples collected in 2021 than in 2020. In 2021, however, 7,342 more assemblies lacked a country. Excluding assemblies without a country therefore left us with 5,218 fewer assemblies from 2021 than from 2020.

<figure class="comparison">
<figcaption>Percentage of assemblies without a recorded country in each collection year</figcaption>
<div style="--share: 1.754%"><span>2019</span> <strong>1.75%</strong></div>
<div style="--share: 4.295%"><span>2020</span> <strong>4.30%</strong></div>
<div style="--share: 11.221%"><span>2021</span> <strong>11.22%</strong></div>
</figure>

These percentages describe how often the country was recorded for deposited assemblies. From these counts alone we cannot tell how many independent samples the researchers collected. For example, in a clinical study they may have collected several isolates from one person. A surveillance programme may also account for many assemblies for which staff followed the same reporting conventions. Even with a country and year for every assembly, we would still need to consider which studies contributed the samples.
### Reproducibility of the ATB study
We published the counts and queries in the [ATB report](https://github.com/leomrtns/microbial-catalogue/tree/main/experiments/atb-202408). We could find no explicit licence for redistributing the Forde group’s export at the revision we used. We therefore omitted the complete table and the individual records for the 2020 selection from the repository.

| File | What can be checked |
| --- | --- |
| `coverage.csv` | Counts for all four combinations of country and year, including assemblies for which both were missing |
| `coverage_by_year.csv` and `coverage_by_year.sql` | Total assemblies per year and the 988,399 assemblies without a recorded year |
| `selection.sql` | Which records we selected from 2020 and how we excluded those without a country |
| `initial.json` and `restart.json` | On the first run we imported both releases together into one file (a partition). On the second we reused it without changing the list of imported files (the manifest). |
| `outputs.json` | Versions of the source data and software, SHA-256 checksums, file sizes and counts of distinct identifiers |

To rebuild the tables on your computer, use the [ATB plan](https://github.com/leomrtns/microbial-catalogue/blob/main/experiments/atb-202408.toml) and follow the [instructions for importing the published metadata](https://github.com/leomrtns/microbial-catalogue/blob/main/docs/catalogue.md#run-with-the-published-metadata) and saving a study view in Part III. Run the saved SQL queries on the `records` table.

For the original report we used [pilot revision 6c33c9f](https://github.com/leomrtns/microbial-catalogue/tree/6c33c9fb7bbeaf20f86fe8df9dfe3827ac3e9054). All six fields of every imported row matched the corresponding values in the compressed, tab-separated source file (TSV). We compared the saved 2020 extract with the rows returned by `selection.sql`. Every row occurred the same number of times in both. When we repeated the import from scratch, the complete Parquet file was identical byte for byte to the first one.
#### Check the comparison offline
In the [summary query](https://github.com/leomrtns/microbial-catalogue/blob/main/experiments/atb-202408/coverage_by_year.sql) we counted both nulls and the text `NA` as missing countries. We grouped all assemblies without a collection year in a separate row. You can check the resulting totals using just the published table of annual counts. Run the following Python example from the repository root.

```python
import csv
from pathlib import Path

# Keep the undated group for the total across the two releases.
path = Path("experiments/atb-202408/coverage_by_year.csv")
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

The last line gives the total number of assemblies and the number for which the year was missing. If we excluded the undated assemblies, we would estimate how often the country was recorded among dated assemblies. We would overestimate how often the country was recorded in the collection as a whole, because the undated assemblies were also more likely to lack a country.
#### Reproducing the counts
To repeat the count independently of the pilot software, download the Forde group’s 12.1 MB table as in the Python example below. We specify the public GitHub repository, the revision we used and the path to the complete file. Before counting the rows, we compare the SHA-256 checksum of the compressed file with the checksum recorded for the original study.

Following the authors’ [curation notes](https://github.com/FordeGenomics/Metadata_AllTheBacteria/blob/0776371a03c1765caaa49e430f58771c755a2732/202408/atb_metadata.ipynb), we counted empty fields and `NA` as missing. In the file we used, every missing value in the two fields was `NA` and every recorded year had four digits. In the example, `present` holds two values. The first is true if we have a country and the second is true if we have a year. The four possible combinations correspond to the four rows above the total in the first table of counts.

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
We wanted to know whether the Forde group had included exactly the same assemblies in their high-quality export as they had marked in the full ATB table. We could match the two files by assembly identifier and compare the six fields for each assembly. For the other tables we first needed to establish what each identifier referred to.

We imported six tables. Two describe ATB assemblies. One contains genome classifications from the Genome Taxonomy Database (GTDB). The remaining three concern the Minimum Information about a Tailoring Enzyme (MITE) database and its links to MIBiG, a database of characterised biosynthetic gene clusters. Each row in the following table gives the number of records we checked and the meaning of a single record.

| Table | Rows | Observation |
| --- | ---: | --- |
| `records` | 2,440,377 | One ATB assembly from r0.2 or the August 2024 increment |
| `atb_hq` | 2,346,079 | One assembly in the Forde group’s separate high-quality export |
| `gtdb_r232` | 901,341 | One genome classification under the shortened assembly accession used by MultiTax |
| `mite_entries` | 563 | One MITE accession and its status |
| `mibig_links` | 357 | One association between a MITE entry and a MIBiG entry, identified by their two accessions |
| `link_references` | 529 | One citation for an association between a MITE entry and a MIBiG entry |

In the Forde group’s complete ATB table, the authors marked the high-quality assemblies with `T`. We found exactly those assemblies in their separate high-quality export. All six fields agreed for every assembly. We kept the remaining 94,298 assemblies in the catalogue as well. Since both tables came from the same authors, we could check the consistency of the two exports but could draw no independent conclusion about assembly quality.
### Taxonomic representation
[Parks et al. (2022)](#ref-parks-2022) describe the Genome Taxonomy Database. We used release R232 as distributed by MultiTax and kept all four columns. For each genome we have its shortened assembly accession, its full taxonomic lineage and an indication of whether it represents that lineage. The fourth column contains the taxon identifier assigned by the National Center for Biotechnology Information (NCBI).

To match records across the two collections we would need a separate table linking the shortened assembly accessions in MultiTax to sample identifiers in ATB.

We counted 878,998 bacterial and 22,343 archaeal records in the GTDB table. We grouped the records by their full GTDB classification, down to species. Each of the 199,923 distinct lineages had one designated representative. In 139,297 lineages, the representative was the only accession.

For 40,138 of the lineages, we found more than one NCBI taxon identifier for the same GTDB classification. Together, these lineages included 690,486 accessions. NCBI sometimes assigns an identifier to a more specific taxon. If we kept only the NCBI identifier of the representative genome, we would lose the distinctions among the other members of its lineage.
### What a link counts
In the MITE database described by [Rutz et al. (2026)](#ref-rutz-2026), curators link entries for enzymes to records of characterised biosynthetic gene clusters in MIBiG. We used MITE 1.33 and the links that the curators recorded for MIBiG 4.0.1. The curators may cite several papers for the same pair of accessions, and they may cite one paper for several pairs.

To see how many different pairs of accessions these citations refer to, run this Python example from the repository root. You can use the [tables we extracted from MITE](sources.md#linked-tables) without downloading any additional files.

```python
import csv
from pathlib import Path

# Keep both identifiers so that each citation resolves to one association.
folder = Path("experiments/linked-metadata")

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

The first number is the count of citations. The second is the number of distinct pairs of accessions for which the curators listed at least one citation. The third is the number of distinct MIBiG accessions in the full list of pairs.

Every recorded pair had at least one citation in this edition. The 357 pairs involved **172 MIBiG accessions**. The curators linked 348 active MITE entries to 169 clusters and nine retired entries to eight clusters. Five clusters occurred in both groups, so we would count those five twice if we added the two cluster counts. We also found 206 MITE entries with no recorded link. We could count these only because we kept a separate list of all the MITE identifiers.

Among 529 citation rows we counted 314 distinct publication identifiers as written by the curators. After we removed whitespace at each end, 313 remained. When we also ignored differences between upper and lower case, we counted 308. These are counts of distinct strings. To count publications we would also need to check which identifiers referred to the same work. We retained the original text of each citation.
### Reproducibility of the linked study
In the [report on linked metadata](https://github.com/leomrtns/microbial-catalogue/tree/main/experiments/linked-metadata) we include the GTDB table in Parquet format, the three tables we extracted from MITE and the aggregate results. See the [licence inventory](sources.md#linked-tables) for the terms of redistribution and the [SQL queries](https://github.com/leomrtns/microbial-catalogue/tree/main/experiments/linked-metadata/queries) for the definitions of each group and the denominators we used. You can recalculate the GTDB and MITE summaries from the files in the repository. You need both Forde exports to check which ATB assemblies were in the high-quality subset.

To repeat the full comparison, use the [command in the report](https://github.com/leomrtns/microbial-catalogue/tree/main/experiments/linked-metadata#reproduction). It downloads any missing inputs and writes the results to a separate directory. We used [pilot revision 0510cf0](https://github.com/leomrtns/microbial-catalogue/tree/0510cf0a4dabf3091c2d1af55b8f198f2cac7149) and the input checksums in `experiments/linked-metadata.toml`.

In the original [audit](https://github.com/leomrtns/microbial-catalogue/blob/main/experiments/linked-metadata/audit.json), we compared 5,689,246 rows across the six tables, in the order in which they occurred in each file. Every imported field matched its value in the corresponding text file. For MITE, we compared the imported fields with the three CSV files that we had extracted. We also checked the counts independently against the underlying MITE records.

On the first run we saved the six tables in separate Parquet files (partitions). When we restarted the import, the software reused all six files and left the manifest unchanged. We also repeated the import from scratch with DuckDB 1.5.6 and obtained identical report files, byte for byte.
## Representation of surveillance studies
In 2026 the ATB authors published [counts by study purpose](https://github.com/AllTheBacteria/atb-paper/tree/98181f8429bddbb1bf98d3a70c1ce8651633f869/figure1) under the [MIT licence](https://github.com/AllTheBacteria/atb-paper/blob/98181f8429bddbb1bf98d3a70c1ce8651633f869/LICENSE). For each of the 20 species in their Figure 1, the authors give separate counts of isolates from surveillance studies and research studies. They also give a count for isolates of unknown study purpose. We added the counts across species for each of these three categories. Of 2,081,918 observations, 974,978 were labelled surveillance, 589,437 research and 517,503 unknown.

Of the observations classified as surveillance, 524,795 (53.83%) were for one species. If we pooled the surveillance isolates of all 20 species, the frequency of a gene in that one species would consequently have a large influence on our estimate. The authors published these counts for groups of isolates. To associate a clinical observation with an individual ATB record, we would need additional information about that isolate, as in the work of the CABBAGE consortium on antimicrobial susceptibility.
### Reproducing the study totals
In the [copy in this repository](https://github.com/leomrtns/microbial-catalogue/blob/main/experiments/example-data/study_counts.csv), we replaced each species name with a group identifier and kept the three counts for each group. You can therefore check what proportion of surveillance observations came from the largest group even without the species names. Run this example from the repository root.

```python
import csv
from pathlib import Path

with Path("experiments/example-data/study_counts.csv").open(encoding="utf-8", newline="") as source:
    groups = list(csv.DictReader(source))

# The denominator for the largest share is the surveillance column alone.
surveillance = [int(row["surveillance"]) for row in groups]
totals = [sum(int(row[field]) for row in groups)
          for field in ("surveillance", "research", "unknown")]
print(len(groups), sum(totals), totals)
print(max(surveillance), f"{max(surveillance) / sum(surveillance):.2%}")
```
## What has been checked
We checked metadata and published cross-references. We have yet to verify the original files in which the ATB authors reported predictions of biosynthetic regions made with GECCO. We did not establish any links between those regions and gene loci in ATB assemblies. The historical downloads from the European Nucleotide Archive (ENA) also remain unverified.
### Scope of testing
To test what happens when an import restarts or when two releases overlap, we used rows from the ATB archive inventory as administrative records. In another test we registered the inventory itself as a file in the catalogue and checked its size in bytes and its checksum. We carried out both tests in temporary directories. We have yet to register an actual PanMAN archive of genome sequences, import the May 2025 increment of ATB metadata or run the tests on a USB hard drive.

For two published tables we compared counts before and after converting the data from CSV to Parquet. We used the dates and quality flags published by the ATB authors to test how the software handles downloads and missing values. With the MITE tables we could also check whether citations still referred to the correct pairs of accessions after import. To verify the field names and types in a particular ENA export, we would need that export.

In temporary directories we also tested how the software handles interrupted transfers, missing fields and invalid identifiers. When you import your own data, the pilot does not read any files from the test suite.
### Computational benchmarks
We recorded which files the software built on the first run and which it reused on the second. The manifest stayed unchanged. Reusing a table still involves reading files and calculating checksums. We would need to time those operations on the laptop’s external drive to estimate the saving.

To make that comparison we would time the initial import, a restart with unchanged files and the addition of a new release separately. For each run we would record the sizes of the inputs and outputs so that we could compare the times for similar amounts of data. We would also measure peak memory use and the disk space needed for temporary files to see whether we could still save a separate copy of the records selected for a study. We have no such measurements for the external drive.
### Recognise older outputs
Early versions of the software included a demonstration with sample records and performance reports. If you still have those files, exclude them from your analysis. They are unsuitable for research.

The importer compares the SHA-256 checksum of each input with the checksums of the original demonstration CSVs and rejects a match. If you compare two snapshots, the software checks which inputs you used by reading the manifest in each directory. It rejects a snapshot made from those demonstration files even if you have renamed the directory. We cannot detect arbitrary edits by comparing checksums with those of the original demonstration files. A different checksum is no guarantee that a file is genuine.

When you run the pilot with a new export, keep the original file and record where and when you obtained it. Before interpreting the results, compare the imported values with the source and check that missing values still occur in the same places.
## References
<a id="ref-hunt-2024"></a>Hunt et al. (2024). [AllTheBacteria, bacterial isolate genomes from public sequencing archives]. *bioRxiv, preprint*. [doi:10.1101/2024.03.08.584059](https://doi.org/10.1101/2024.03.08.584059)

<a id="ref-parks-2022"></a>Parks et al. (2022). GTDB: an ongoing census of bacterial and archaeal diversity through a phylogenetically consistent, rank normalized and complete genome-based taxonomy. *Nucleic Acids Research*. [doi:10.1093/nar/gkab776](https://doi.org/10.1093/nar/gkab776)

<a id="ref-rutz-2026"></a>Rutz et al. (2026). [Minimum Information about a Tailoring Enzyme (MITE)]. *Nucleic Acids Research*. [doi:10.1093/nar/gkaf969](https://doi.org/10.1093/nar/gkaf969)
