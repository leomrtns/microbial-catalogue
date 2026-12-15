# Microbial databases
For a catalogue that retains differences among bacterial isolates, we would keep the AllTheBacteria (ATB) assemblies and annotations already available to the project. The Forde group curated the country and collection year for these assemblies. WhatsGNU-ATB records which genomes contain each exact protein sequence. The EMBL-EBI AMR Portal relates a subset of the assemblies to measurements of antimicrobial susceptibility. These contributions describe some of the same isolates.

The choice of a second collection depends on what we want to count. PanGBank gives a useful account of gene families within species and distinguishes families with multiple copies. The Global Microbial Gene Catalogue (GMGC) extends the comparison across habitats, including genes that could not be assigned to a genome. Logan covers a much wider range of public sequencing runs. For many environmental studies, SPIRE and Metalog provide more detailed accounts of where and how the specimens were collected.

A collection of published trees answers a different need. The tree can tell us how the copies in one family are related, conditional on the alignment and the evolutionary model. A pangenome graph can tell us which families occur next to each other, or which sequences the authors aligned, depending on the type of graph. The [comparison of pangenomes](families.md) explains why the distinction matters when interpreting a phylogeny.
## Access and reuse
We consider only material obtainable without personal credentials or individual approval for the local catalogue. For redistribution, we also require permission to share the particular files or an adaptation of them. A freely browsable description of a database establishes neither condition. We distinguish the following claims throughout the review.

| Description | What we can conclude |
| --- | --- |
| Public download without registration | The provider documents a way to obtain the file without signing in, or we retrieved it anonymously. Its licence still matters. |
| Free of charge | There is no fee for the stated use. An account or limits on reuse may still apply. |
| Open data | The terms allow use, modification and redistribution by anyone, including for commercial purposes. Attribution or share-alike obligations may apply. |
| Restricted access or reuse | A login or approval limits access. Conditions such as academic use only or a non-commercial licence limit reuse, even when the files can be downloaded anonymously. We exclude these products from the proposed collection. |
| Unconfirmed | We could not establish the relevant permission or access route. The resource can still inform the design of the catalogue. |

[Wilkinson et al. (2016)](https://doi.org/10.1038/sdata.2016.18) describe the FAIR principles of findability, accessibility, interoperability and reusability. Principle A1.2 explicitly allows authentication and authorisation where necessary. A resource can meet that principle and still require credentials. Conversely, an openly licensed file may have poor metadata and no persistent identifier. We have not assigned a FAIR rating to any database.

The [Open Definition](https://opendefinition.org/od/2.1/en/) provides a useful test of what the licence permits. [CC0](https://creativecommons.org/publicdomain/zero/1.0/) is a public domain dedication with a fallback licence. [CC BY](https://creativecommons.org/licenses/by/4.0/) requires attribution. [CC BY-SA](https://creativecommons.org/licenses/by-sa/4.0/) adds a condition on how adaptations are shared. A licence for a paper, a web application or a computer program does not automatically cover its data.
### Collections with documented reuse terms
These are the strongest candidates for comparisons that we may want to distribute. Each entry concerns a specific product. In particular, the terms for a deposited gene catalogue need not cover every file at the same institution.

| Product | Intended use | Documented terms |
| --- | --- | --- |
| [ATB assemblies and metadata listed by AWS](genomes.md) | Retain isolate diversity | Public bucket, MIT terms in the registry. The listing does not cover every third-party annotation. |
| [UniProt and OMA](families.md) | Compare sequence clusters with groups defined by common ancestry | Public bulk files, CC BY 4.0 by default |
| [GTDB taxonomy](genomes.md) | Count the genera represented in a family | Public bulk files, CC BY-SA 4.0 |
| [Ocean Microbiomics Database and SMAG](metagenomes.md) | Compare environmental coverage in ocean and soil collections | Public archives, CC BY 4.0 according to the cited inventories |
| [Wastewater gene catalogue and strain representatives](metagenomes.md) | Distinguish distribution across treatment systems from distribution across species | Public Figshare deposit, CC BY 4.0 according to the cited inventory |
| [HRGM2 deposits](gut.md) | Compare genomes before and after dereplication | Public Zenodo data listed under CC0 |
| [ICRGGC gene and genome deposits](gut.md) | Compare a chicken gut gene catalogue with reconstructed genomes | Public Figshare records, CC BY 4.0 |
| [EMBL-EBI AMR Portal tables](specialist.md) | Describe the extent of clinical reporting | Public bulk tables, CC BY 4.0 |

The Forde group file is an example of the distinction between availability and reuse. We could read it without credentials and report counts of missing fields. We found no explicit licence covering redistribution of their curated file. We therefore link to the deposit and report the aggregate counts below. PanGBank, Logan and GMGC each have a separate discussion of what we could establish about their terms.
## Guide to the review
| Subject | Coverage |
| --- | --- |
| [Genome collections](genomes.md) | ATB and its derivatives, BakRep, GenBank, RefSeq, GTDB, StrainInfo, BacDive, LPSN and curated isolate records |
| [Logan and Logan50](logan.md) | Public runs, protein clusters and the space occupied by links to their members |
| [Metagenomes and their environments](metagenomes.md) | SPIRE, Metalog, MGnify, gcMeta, GEM, mOTUs, DeepOmics, GMGC, small proteins and gene catalogues from oceans, soils, inland waters and wastewater treatment systems |
| [Gut collections across hosts](gut.md) | UHGG, HRGM, HumGut, cultured isolates, oral and intestinal collections from humans and other animals, proGenomes and Phylogenize2 |
| [Pangenomes, protein families and orthology](families.md) | PanGBank, PPanGGOLiN, other graph representations, UniRef, Bakta, OMA, eggNOG, BUSCO, PhylomeDB and published comparisons with TreeFam |
| [Clinical and specialist resources](specialist.md) | CABBAGE, the AMR Portal, reference collections and software, plasmid records, compounds and population surveillance |

Each chapter closes with an application to the catalogue and to phylogenomics. The four plots drawn from published counts are part of the guide. The two original GTDB figures load from the authors’ repository and require a connection.

The examples use Python 3 and its standard library or Bash with curl and standard Unix utilities. Each reads a public table or a description of a collection into memory and prints a summary. For a one-off catalogue we would keep the source, licence and identifiers with each chosen file. The examples use fixed tables where we report exact counts and live documentation where we want to check the provider’s current description. No periodic update is required.
## Comparing gene catalogues
The number of entries in a published catalogue is a poor guide to the number of families it would contribute to ours. The following examples illustrate the problem. The links lead to the sources and access conditions for the counts.

| Collection | Material sampled | What the authors counted |
| --- | --- | --- |
| [GMGC](metagenomes.md#global-microbial-gene-catalogue) | 13,174 metagenomes across 14 habitats | 303 million nucleotide clusters and about 32 million protein families |
| [Tibetan Plateau](metagenomes.md#aquatic-habitats-of-the-tibetan-plateau) | 498 aquatic metagenomes | 296 million non-redundant genes, with separate tables for genome membership and UniRef50 annotations |
| [RGMGC](gut.md#ruminant-digestive-tract) | 370 samples across seven ruminant species | About 154 million non-redundant genes across ten parts of the digestive tract |
| [PIGC](gut.md#pig-gut) | 787 pig gut metagenomes | From 7.25 to 48.7 million entries for the same material, depending on the clustering criterion |
| [ICRGGC](gut.md#chicken-gut) | 805 chicken gut metagenomes | About 16.6 million genes and 12,339 reconstructed genomes |
| [Mouse gut](gut.md#mouse-gut) | 184 mice in the study by Xiao and colleagues | About 2.6 million non-redundant genes. The Sanger MGBC counts genomes and species in a separate collection. |

For a comparison on a laptop, the chicken study is a particularly useful starting point. The authors report separate deposits for genes and genomes, together about 12 GB, with explicit permission for reuse. The important question for our catalogue is how often we can trace a gene back to a particular copy in an assembly. The presence of both deposits alone does not establish that correspondence. A gene known only from a sample remains informative about habitat, even when it cannot be assigned to a genus.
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
The Python example reads only the curated table. The variable `repository` gives the address of the Forde group’s files on GitHub. The commit identifier in `revision` selects the exact copy corresponding to the two batches of assemblies we have. The path ending in `.tsv.gz` selects the complete table. The recorded size and digest belong to this file alone. A different table would need its own checks.

For each record, `present` holds two truth values in the order country, year. Each combination identifies one row in the table above. A successful integrity check establishes which file we counted. It says nothing about whether a submitted date or location is correct.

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

Among the rows with a known country, 1,381,588 out of 1,741,674 also have a year (79.33%). Across the full collection, the corresponding proportion is 59.50%. Restricting the study to locations that can be mapped therefore changes the apparent coverage of the date field.
## Storage on a laptop
A public bulk release can mean a small table of attributes, a collection of annotations or every underlying sequence. The distinction matters on a laptop with an external 6 TB disk. The following sizes refer to different products. Some are alternatives to one another.

| Collection | Material | Size | Basis |
| --- | --- | ---: | --- |
| [Forde group](genomes.md) | Country, year and four other fields for the full ATB 202408 collection | 12.1 MB | Measured here |
| [GEM](metagenomes.md) | Metadata for reconstructed genomes from several environments | 12.4 MB | Independent inventory |
| [ICRGGC](gut.md#chicken-gut) | Gene catalogue and genome collection, respectively | 4.3 and 7.8 GB | Independent inventory |
| [Logan v1.2](logan.md) | Run inventory with SRA metadata | 11 GB | Authors |
| [ATB 0.2](genomes.md) | Assemblies grouped for compression | 89 GB | Authors |
| [HRGM2](gut.md) | Gut genomes before dereplication | 179 GB | Independent inventory |
| [Logan50](logan.md) | Representatives and one direction of the membership tables | 1.40 TB | Calculated from published sizes |
| [ATB 0.2 and 2024-08](genomes.md) | Bakta annotations | 1.6 TB | Authors |
| [mOTUs DB 4.0](metagenomes.md) | Genome archive | 2.7 TB | Independent inventory |
| [Logan v1.2](logan.md) | All contigs | 684 TB | Authors |

For a small comparison of real metadata, the first two tables are particularly useful. One describes isolates and the other genomes reconstructed from communities. The two tables illustrate differences in the geographical precision of public records. The Forde table preserves a country but no description of habitat. Its records alone cannot support a comparison of habitats. For a comparison of genome selection, HRGM2 is more informative because its authors also released the records they excluded.

For the larger products, a compressed archive that fits on disk can leave too little room for a second copy during conversion. On a USB hard drive the distribution of records among files also matters. None of the published sizes answers how long it would take to retrieve a particular set of observations.
## Overlap between collections
| Earlier material | Subsequent use | What the later source adds |
| --- | --- | --- |
| Blackwell and colleagues’ 661k assemblies | BakRep and ATB | Different annotation and classification histories for many of the same isolates |
| ATB 0.2 and 2024-08 | Forde group and WhatsGNU-ATB | Curated sample attributes in one case and exact protein membership in the other |
| ATB assemblies and separately collected clinical records | EMBL-EBI AMR Portal | A link between an isolate and measurements, where identifiers agree |
| Public sequencing runs | ATB and Logan | Separate assemblies of some of the same material, with much broader coverage in Logan |
| Public metagenomes | SPIRE and Metalog | Reconstructed genomes and curated descriptions of the samples, respectively |
| UHGG | MGnify, HRGM and HumGut | Distribution of the catalogue, expansion of its coverage or selection of representatives |
| GTDB species groups | PanGBank | Pangenomes summarising families and their neighbourhoods within the genomes assigned to each group |
| Public metagenomes and isolate collections | GMGC, GMSC and habitat catalogues | Different definitions of genes and proteins, with partial overlap of the source material |
| PLSDB | PlasmidSurfer | A visual representation of a subset of existing records |

Overlap extends to resources that look like independent surveys of microbial diversity. [Speth et al. (2025)](https://doi.org/10.1093/bioadv/vbaf280) brought several collections together in [GlobDB](https://globdb.org/). The [account of release 226 by the Phylogenize2 authors](https://github.com/pbradleylab/phylogenize/blob/cfb73417131e7f06f8cb3b243ee4c838f93a5018/README.md) lists GTDB, mOTUs, SPIRE, GEM, HRGM2 and multiple MGnify catalogues among its sources. A species represented in GlobDB can therefore appear in several of the chapters in this review. The authors of Phylogenize2 distribute a [derived reference in bulk](https://doi.org/10.5281/zenodo.19607691). We could not confirm a single licence covering all the original inputs.

GlobDB is useful for asking how widely a family occurs across species. By choosing representatives at the species level, we would discard much of the variation that motivated the present project. A family found only in a few strains could go unreported even in a species with thousands of sequenced isolates.
## Records to retain
The proposed catalogue and a selection of genomes for one phylogenomic study serve different purposes. For the catalogue, the observation worth preserving is a particular copy in a particular assembly. Two loci can encode the same protein. A table recording which genomes contain that protein can answer a question about its distribution while discarding the distinction between one copy and two.

For the same reason, a compact representation of roughly 20,000 selected families should distinguish identical sequences from agreement about which families are present. The latter is useful for describing genomes with similar gene complements. The former still depends on whether we compare coding DNA or protein and whether the number of copies agrees. Similarity across the whole genome answers a different question again. We would leave decisions about how many near-identical isolates to retain in a tree to the individual study.

Even when two assemblies agree across all the chosen families, the samples may have been collected years apart in different countries. Retaining only the best documented sample would bias any subsequent account of when and where that gene complement occurred. We can store the shared information once and retain each observation with its own provenance. If two sources disagree about the same specimen, the original values and their sources remain informative.

Finally, coverage depends on what was eligible to be counted. A proportion of sequenced isolates, a proportion of species representatives and a proportion of environmental samples have different denominators. None is an estimate of population prevalence without an account of how the material was sampled.
## Sources and limits
We prepared this review on 15 December 2026. We searched accessible project documentation and curated inventories for microbial gene catalogues, including resources described as gene catalogs, protein catalogues and collections of non-redundant genes. This is a selective review. A general literature search was unavailable. We cite primary papers where we could identify them and distinguish preprints from published articles. For several metagenomic collections we also cite a dated [independent inventory](https://github.com/inspirewind/awesome-mag/tree/de1ab0cbaa0ad7e9a260be6aeacb70cf5479dac5/sources). We could not inspect every paper or portal directly. An unresolved name or link gives us no basis for concluding that a service has closed.

The sizes and counts in the review come from published releases or calculations based on them. We checked the Forde group table directly. The short examples also check selected public inventories and reporting tables. We did not test bulk transfers of genome or annotation archives. Public browsing, permission to download and permission to redistribute a collection are separate matters. Where the only licence we found concerned software, we report the rights to the underlying records as unconfirmed.
## Applications to the catalogue and phylogenomics
A comparison of the ATB isolates with a species catalogue such as GTDB or GlobDB can quantify how much apparent diversity depends on the number of isolates sampled per species. The catalogue can distinguish families represented in many genomes of a few species from those represented in fewer genomes spread across many species. Both may be equally common among assemblies. Only the second group covers a broad range of species relationships.

[guenomu](https://github.com/leomrtns/guenomu/tree/033bd1c94db14ef17e547c5f4d2ddc9305e919ac) can estimate how consistently those two groups support the same relationships when published gene trees are available for comparable taxa. In the [hierarchical Bayesian model of de Oliveira Martins, Mallo and Posada (2016)](https://doi.org/10.1093/sysbio/syu082), each family can contain several copies per species and its own set of species. The distribution of species trees describes uncertainty about those relationships. Counting how often a family occurs in ATB cannot supply that distribution. Each gene tip still needs a known association with its species, and the catalogue preserves which copies occurred together in one assembly.

[genefam-dist](https://github.com/leomrtns/genefam-dist/tree/a49679cbc10c28843ddb285f3e58caa86466072b) can identify the families whose published gene trees distinguish alternative placements of a lineage. The *tree signal* of a family is a vector of scores relative to reference trees specified in advance. We can interpret the scores alongside the number of species and gene copies observed for each family. Small distances to all references may simply reflect a lack of taxa on which the trees could disagree. Comparisons between vectors require the same reference trees and the same definitions of distance.

[ASTRAL-Pro](https://github.com/chaoszhang/A-pro) and [ASTRAL-Pro 2](https://doi.org/10.1093/bioinformatics/btac620) consider relationships among sets of four species in the presence of paralogy. A family represented in only three species contributes no four-species comparison, even if it has thousands of copies. For this reason the distribution of the number of species per family is informative alongside that of the number of copies. Families confined to a few species remain of interest for the catalogue itself.
