# Sampling and metadata
The AllTheBacteria (ATB) metadata include more assemblies from samples collected in 2021 than in 2020. If we require a recorded country as well as a collection year, the order reverses.
## Country and collection year in ATB
We read the complete compressed table `202408/output/atb202408_metadata.tsv.gz` from the [Forde group’s December 2026 deposit](https://github.com/FordeGenomics/Metadata_AllTheBacteria/tree/0776371a03c1765caaa49e430f58771c755a2732). It covers ATB release 0.2 and the August 2024 increment. We included all assemblies, irrespective of the authors’ quality flag.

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
### Reproducing the counts
The Python example reads the Forde group’s 12.1 MB table. The address consists of the public GitHub repository, the revision used for the table above and the path to the complete file. The SHA-256 digest identifies that copy.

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
## Country coverage by collection year
The Forde group combined ATB release 0.2 and the August 2024 increment. Their table includes assemblies irrespective of the quality flag. The [annual counts](https://github.com/leomrtns/microbial-catalogue/blob/main/results/atb-202408/coverage_by_year.csv) give the number of assemblies for which a country was recorded among all those assigned to each collection year. We show the years on either side of the 2020 study selection.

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
### Check the comparison offline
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

The last line gives 2,440,377 assemblies in all and 988,399 without a year. Excluding the latter before calculating overall coverage would answer a different question. The joint distribution of country and year shows how strongly the two omissions are associated.
## Precision and provenance
A habitat label can refer to the sampled material, the host or the surrounding environment. A river sediment sample belongs to a freshwater study, but a comparison with the water column requires the original material to be known. The same problem arises in host studies when a broad label such as *gut* obscures the part of the digestive tract sampled. For a comparison across studies we would retain the original description alongside the term assigned for the comparison.

A field headed *date* may describe specimen collection, sequencing, deposition or retrieval of the metadata. Only the first gives direct evidence about when the organism was sampled. A year gives less precise evidence than a day, but it may be sufficient to assign an observation to a study period. A reported interval spanning two periods can be left unresolved and counted separately. Substituting the first day of the interval would assign every such record to the earlier period.

A country can likewise describe the place of collection or the institution that submitted the record. A curated assignment and the free text from which it was derived share a source. Retaining both allows us to check the interpretation. A later correction to that assignment changes the description of the sample without adding an observation. The European Nucleotide Archive exports and the curated ATB table preserve different amounts of this history.
## Implications for a study
For a comparison across years we would first report the numbers of eligible assemblies contributed by each study. If a change in coverage is concentrated in a few large studies, restricting the comparison to studies represented in both years could alter the result. That restriction would also exclude genuinely new sampling programmes. An annual total alone cannot distinguish these explanations.

The same issue affects comparisons of gene trees. A restriction on geographical information can remove every representative of a lineage from one family while leaving several in another. Before interpreting a change in support for a particular branch, we would establish which families still contain the taxa needed to distinguish its alternatives. The examples with guenomu and genefam-dist explain why a change in the number of informative trees matters.
