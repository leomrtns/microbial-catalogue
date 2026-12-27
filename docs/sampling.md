# Sampling and metadata
The [AllTheBacteria (ATB) metadata](genomes.md#forde-group-metadata) include more assemblies from samples collected in 2021 than in 2020. If we require a recorded country as well as a collection year, the order reverses.
## Country coverage by collection year
The Forde group combined ATB release 0.2 and the August 2024 increment. Their table includes assemblies irrespective of the quality flag. The [annual counts](https://github.com/leomrtns/microbial-catalogue/blob/main/results/atb-202408/coverage_by_year.csv) give the number of assemblies for which a country was recorded among all those assigned to each collection year. We show the years on either side of the [2020 study selection](results.md#cumulative-atb-metadata).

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

These percentages describe reporting within the deposited collection. They tell us little about the number of independent sampling events in each year. In a clinical study, several isolates may come from one person. A surveillance programme can contribute many assemblies with the same reporting conventions. The [composition of the ATB collection](genomes.md#representation-of-surveillance-studies) matters even when every record has both fields.
## Check the comparison offline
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

The last line gives 2,440,377 assemblies in all and 988,399 without a year. Excluding the latter before calculating overall coverage would answer a different question. The [joint distribution of country and year](databases.md#country-and-collection-year-in-atb) shows how strongly the two omissions are associated.
## Precision and provenance
A field headed *date* may describe specimen collection, sequencing, deposition or retrieval of the metadata. Only the first gives direct evidence about when the organism was sampled. A year gives less precise evidence than a day, but it may be sufficient to assign an observation to a study period. A reported interval spanning two periods can be left unresolved and counted separately. Substituting the first day of the interval would assign every such record to the earlier period.

A country can likewise describe the place of collection or the institution that submitted the record. A curated assignment and the free text from which it was derived share a source. Retaining both allows us to check the interpretation. A later correction to that assignment changes the description of the sample without adding an observation. The [European Nucleotide Archive exports](download.md) and the [curated ATB table](genomes.md#interpreting-the-metadata) preserve different amounts of this history.
## Implications for a study
For a comparison across years we would first report the numbers of eligible assemblies contributed by each study. If a change in coverage is concentrated in a few large studies, restricting the comparison to studies represented in both years could alter the result. That restriction would also exclude genuinely new sampling programmes. An annual total alone cannot distinguish these explanations.

The same issue affects comparisons of gene trees. A restriction on geographical information can remove every representative of a lineage from one family while leaving several in another. Before interpreting a change in support for a particular branch, we would establish which families still contain the taxa needed to distinguish its alternatives. The [examples with guenomu and genefam-dist](families.md#estimating-species-relationships) explain why a change in the number of informative trees matters.
