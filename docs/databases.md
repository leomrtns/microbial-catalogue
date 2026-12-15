# Microbial databases
For a catalogue that retains differences among bacterial isolates, we would keep AllTheBacteria (ATB) as the starting collection. Three other projects have already done some of the work we envisaged. The Forde group curated country and year for the two releases of interest. WhatsGNU-ATB catalogued exact protein sequences and their distribution among assemblies. The EMBL-EBI AMR Portal relates a subset of the assemblies to observations of antimicrobial susceptibility.

The strongest reason to look beyond ATB is the range of environments in which we might find a family. Logan includes sequencing runs from mixed communities as well as isolates. SPIRE and Metalog offer more information about the samples behind many metagenomes. Which resource we prefer depends on whether we want to attribute an observation to a genome or to the material collected at a particular place and time.

Each chapter closes with a discussion of how the choice of records affects the catalogue and the interpretation of phylogenies. The four plots drawn from published counts are part of the guide. The two original GTDB figures load from the authors’ repository and require a connection.

The examples use published metadata or release inventories. They require Python 3 with its standard library or Bash with curl and standard Unix utilities. Each example stands alone, reads into memory and prints a summary. No example needs a local copy of a genome archive.
## Guide to the review
| Question | Where to look |
| --- | --- |
| How many of our assemblies have a country and a year? | The counts below come from the full Forde group table. |
| Which other databases contain the same isolates? | [Genome collections](genomes.md) covers the origins of ATB and BakRep, the ATB derivatives, GenBank, RefSeq, GTDB, StrainInfo, BacDive, LPSN and curated isolate records. |
| Could Logan replace the assemblies or the protein catalogue? | [Logan and Logan50](logan.md) compares releases, the protein clusters and the space needed for their membership tables. |
| Which records link a gene or a reconstructed genome to its environment? | [Metagenomes and their environments](metagenomes.md) covers SPIRE, Metalog, MGnify, gcMeta, GEM, mOTUs, DeepOmics, GMGC and community profiles, with examples from oceans, soils and rivers. |
| How much within-species variation survives selection? | [Human gut collections](gut.md) compares UHGG, HRGM, HumGut and cultured isolates. It also covers oral and ruminant collections, the wider proGenomes collection and Phylogenize2. |
| Can two genomes share a family profile yet differ in their paralogues? | [Protein families and orthology](families.md) considers what UniRef, Bakta, OMA, eggNOG and BUSCO record and discusses published examples from TreeFam and OMA. |
| How do clinical observations, names and sequences relate to one another? | [Clinical and specialist resources](specialist.md) covers CABBAGE, the AMR Portal, reference databases and software, plasmid collections, compounds and population surveillance. |
## Country and collection year in ATB
We read the complete compressed table `202408/output/atb202408_metadata.tsv.gz` from the [Forde group’s December 2026 deposit](https://github.com/FordeGenomics/Metadata_AllTheBacteria/tree/0776371a03c1765caaa49e430f58771c755a2732). It covers ATB release 0.2 and the August 2024 increment. The authors also provide a smaller table restricted to assemblies that passed their quality criteria. The counts here include **all rows**, irrespective of that flag.

| Country recorded | Year recorded | Rows | Percentage of all rows |
| --- | --- | ---: | ---: |
| Yes | Yes | 1,381,588 | 56.61% |
| Yes | No | 360,086 | 14.76% |
| No | Yes | 70,390 | 2.88% |
| No | No | 628,313 | 25.75% |
| Total | | 2,440,377 | 100.00% |

Country was recorded for 1,741,674 rows (71.37%) and year for 1,451,978 (59.50%). Requiring both would exclude 1,058,789 records. We do not know whether the omissions are distributed evenly among studies. A map restricted to records with dates could therefore differ appreciably from a map based on all available countries.

We counted each row once, excluding the header. We removed surrounding whitespace in the two fields and treated an empty field or the literal `NA` as missing, following the authors’ [curation notes](https://github.com/FordeGenomics/Metadata_AllTheBacteria/blob/0776371a03c1765caaa49e430f58771c755a2732/202408/atb_metadata.ipynb). Neither column contained empty fields. All recorded years consisted of four digits. We did not check the accuracy of individual entries or whether each row represents an independently collected specimen.

The compressed file contained 12,121,411 bytes. Its SHA-256 digest was `d0536b2fa27b313d1198c9ce8bc039ec159de0da2089e69d3aa13375086b29df`. The table is small enough to inspect on a laptop. It provides a direct answer to the question of country and year coverage without requiring the original archives. The authors standardised the locations and dates, so we cannot recover a region within a country or the original precision of a date from these columns.

For comparison, WhatsGNU-ATB includes 2,438,285 of the 2,440,377 assemblies. The [documented exclusions](genomes.md) concern the availability of annotations. We did not count how many assemblies have a country, a year and a protein record. The two totals alone cannot tell us the size of that intersection.

<figure class="comparison">
<figcaption>How often was a collection year recorded?</figcaption>
<div style="--share: 79.325%"><span>Country recorded</span> <strong>79.33%</strong></div>
<div style="--share: 10.074%"><span>Country missing</span> <strong>10.07%</strong></div>
</figure>

Of the 698,703 records without a country, only 70,390 have a year. The difference in coverage is large enough that we should avoid estimating how often both fields are present by multiplying their individual frequencies. Both attributes may be missing for the same reason, for example when a study reports neither. The bars give percentages within each group, calculated from the Forde group table above.
### Reproducing the counts
The following Python example retrieves only the curated table. We check the digest of the compressed bytes before counting anything. The check establishes which file we used. It says nothing about whether a submitted date or location is correct.

```python
import csv, gzip, hashlib, io
from collections import Counter
from urllib.request import urlopen

base = "https://raw.githubusercontent.com/FordeGenomics/Metadata_AllTheBacteria"
revision = "0776371a03c1765caaa49e430f58771c755a2732"
url = f"{base}/{revision}/202408/output/atb202408_metadata.tsv.gz"
with urlopen(url, timeout=60) as response:
    data = response.read(12_121_412)
expected = "d0536b2fa27b313d1198c9ce8bc039ec159de0da2089e69d3aa13375086b29df"
if hashlib.sha256(data).hexdigest() != expected:
    raise ValueError("Unexpected version or incomplete transfer")

counts = Counter()
with gzip.open(io.BytesIO(data), "rt", encoding="utf-8", newline="") as stream:
    for row in csv.DictReader(stream, delimiter="\t"):
        present = tuple(row[key].strip() not in {"", "NA"} for key in ("country", "year"))
        counts[present] += 1
total = sum(counts.values())
print("Country  Year  Rows  Share")
for (country, year), n in sorted(counts.items(), reverse=True):
    print(country, year, f"{n:,}", f"{n/total:.2%}")
```

Among the rows with a known country, 1,381,588 out of 1,741,674 also have a year (79.33%). Across the full collection, the corresponding proportion is 59.50%. Restricting the study to locations that can be mapped therefore changes the apparent coverage of the date field.
## What fits on a laptop?
A public bulk release can mean a small table of attributes, a collection of annotations or every underlying sequence. The distinction matters on a laptop with an external 6 TB disk. The following sizes refer to different products. Some are alternatives to one another.

| Collection | Material | Size | Basis |
| --- | --- | ---: | --- |
| [Forde group](genomes.md) | Country, year and four other fields for the full ATB 202408 collection | 12.1 MB | Measured here |
| [GEM](metagenomes.md) | Metadata for reconstructed genomes from several environments | 12.4 MB | Independent inventory |
| [Logan v1.2](logan.md) | Run inventory with SRA metadata | 11 GB | Authors |
| [ATB 0.2](genomes.md) | Assemblies grouped for compression | 89 GB | Authors |
| [HRGM2](gut.md) | Gut genomes before dereplication | 179 GB | Independent inventory |
| [Logan50](logan.md) | Representatives and one direction of the membership tables | 1.40 TB | Calculated from published sizes |
| [ATB 0.2 and 2024-08](genomes.md) | Bakta annotations | 1.6 TB | Authors |
| [mOTUs DB 4.0](metagenomes.md) | Genome archive | 2.7 TB | Independent inventory |
| [Logan v1.2](logan.md) | All contigs | 684 TB | Authors |

For a small comparison of real metadata, the first two tables are particularly useful. One describes isolates and the other genomes reconstructed from communities. We could compare the precision with which habitats and collection sites are recorded without having to retrieve the underlying sequences. For a comparison of genome selection, HRGM2 is more informative because its authors also released the records they excluded.

For the larger products, a compressed archive that fits on disk can leave too little room for a second copy during conversion. On a USB hard drive the distribution of records among files also matters. None of the published sizes answers how long it would take to retrieve a particular set of observations.
## Which sources overlap?
| Earlier material | Subsequent use | What the later source adds |
| --- | --- | --- |
| Blackwell and colleagues’ 661k assemblies | BakRep and ATB | Different annotation and classification histories for many of the same isolates |
| ATB 0.2 and 2024-08 | Forde group and WhatsGNU-ATB | Curated sample attributes in one case and exact protein membership in the other |
| ATB assemblies and separately collected clinical records | EMBL-EBI AMR Portal | A link between an isolate and measurements, where identifiers agree |
| Public sequencing runs | ATB and Logan | Separate assemblies of some of the same material, with much broader coverage in Logan |
| Public metagenomes | SPIRE and Metalog | Reconstructed genomes and curated descriptions of the samples, respectively |
| UHGG | MGnify, HRGM and HumGut | Distribution of the catalogue, expansion of its coverage or selection of representatives |
| PLSDB | PlasmidSurfer | A visual representation of a subset of existing records |

Overlap extends to resources that look like independent surveys of microbial diversity. [Speth et al. (2025)](https://doi.org/10.1093/bioadv/vbaf280) brought several collections together in [GlobDB](https://globdb.org/). The [account of release 226 by the Phylogenize2 authors](https://github.com/pbradleylab/phylogenize/blob/cfb73417131e7f06f8cb3b243ee4c838f93a5018/README.md) lists GTDB, mOTUs, SPIRE, GEM, HRGM2 and multiple MGnify catalogues among its sources. A species represented in GlobDB can therefore appear in several of the chapters in this review. The authors of Phylogenize2 distribute a [derived reference in bulk](https://doi.org/10.5281/zenodo.19607691). We could not confirm a single licence covering all the original inputs.

GlobDB is useful for asking how widely a family occurs across species. By choosing representatives at the species level, we would discard much of the variation that motivated the present project. A family found only in a few strains could go unreported even in a species with thousands of sequenced isolates.
## What to retain
The proposed catalogue and a selection of genomes for one phylogenomic study serve different purposes. For the catalogue, the observation worth preserving is a particular copy in a particular assembly. Two loci can encode the same protein. A table recording which genomes contain that protein can answer a question about its distribution while discarding the distinction between one copy and two.

For the same reason, a compact representation of roughly 20,000 selected families should distinguish identical sequences from agreement about which families are present. The latter is useful for describing genomes with similar gene complements. The former still depends on whether we compare coding DNA or protein and whether the number of copies agrees. Similarity across the whole genome answers a different question again. We would leave decisions about how many near-identical isolates to retain in a tree to the individual study.

Even when two assemblies agree across all the chosen families, the samples may have been collected years apart in different countries. Retaining only the best documented sample would bias any subsequent account of when and where that gene complement occurred. We can store the shared information once and retain each observation with its own provenance. If two sources disagree about the same specimen, the original values and their sources remain informative.

Finally, coverage depends on what was eligible to be counted. A proportion of sequenced isolates, a proportion of species representatives and a proportion of environmental samples have different denominators. None is an estimate of population prevalence without an account of how the material was sampled.
## Sources and limits
We prepared this review on 15 December 2026. We used project documentation, public source repositories and release records. We cite primary papers where we could identify them and distinguish preprints from published articles. For several metagenomic collections we also cite a dated [independent inventory](https://github.com/inspirewind/awesome-mag/tree/de1ab0cbaa0ad7e9a260be6aeacb70cf5479dac5/sources). We could not inspect every paper or portal directly. An unresolved name or link gives us no basis for concluding that a service has closed.

The sizes and counts in the review come from published releases or calculations based on them. We checked the Forde group table directly. The short examples also check selected public inventories and reporting tables. We did not test bulk transfers of genome or annotation archives. Public browsing, permission to download and permission to redistribute a collection are separate matters. Where the only licence we found concerned software, we have left the rights to the underlying records open.
## From a catalogue to a phylogenomic study
Consider a family that occurs in many assemblies of a few well sampled species. How much of the agreement between its gene tree and a species tree concerns those species alone? For this question we need to distinguish a genome included in the catalogue from a taxon represented in a particular tree. Several strains can belong to one species, just as several copies can belong to one strain. Grouping all these tips by species conceals which copies occurred together. The original assignments to loci and assemblies would still be needed to interpret the result.

[de Oliveira Martins, Mallo and Posada (2016)](https://doi.org/10.1093/sysbio/syu082) describe the hierarchical Bayesian model implemented in [guenomu](https://github.com/leomrtns/guenomu/tree/033bd1c94db14ef17e547c5f4d2ddc9305e919ac). The quantity of interest is a distribution over species trees given collections of gene-family trees. The families may differ in their taxonomic coverage and a species may have several copies. Uncertainty about the history of one family can thus be distinguished from disagreement between histories. A catalogue of family identifiers alone contains no observations of tree topology.

In [genefam-dist](https://github.com/leomrtns/genefam-dist/tree/a49679cbc10c28843ddb285f3e58caa86466072b), the reference trees are specified in advance. A family has a *tree signal*, a vector describing its relationship to those trees. The comparison of two vectors has a clear interpretation only when the corresponding entries refer to the same trees and the same definitions of distance. A small distance need not imply strong support. There may be very few shared taxa on which the trees could disagree.

A third perspective comes from [ASTRAL-Pro](https://github.com/chaoszhang/A-pro) and [ASTRAL-Pro 2](https://doi.org/10.1093/bioinformatics/btac620). Their authors consider relationships among sets of four species in the presence of paralogy. A family represented in only three species contributes no four-species comparison, even if it has thousands of copies. This is a reason to report the distribution of the number of species per family alongside the distribution of the number of copies. For the catalogue itself, families restricted to a few species remain of interest.
