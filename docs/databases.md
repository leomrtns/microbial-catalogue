# Microbial databases
For a catalogue of roughly 20,000 gene families, the [AllTheBacteria assemblies and Bakta annotations](genomes.md) we already have preserve variation among isolates. We can link copies of a gene to the assembly, retain the original sample records and choose representatives later for a particular phylogeny. This matters most for species that dominate the public archives.

Two collections offer useful comparisons. [PanGBank](families.md#pangbank-and-ppanggolin) counts the families present in multiple copies in each assembly. [Microbiome Datahub](metagenomes.md#microbiome-datahub) links predicted proteins to environmental genomes and their habitats. Its authors list the links separately from the sequences, much as we envisage for the local catalogue.

[Biosynthetic gene clusters](families.md#biosynthetic-gene-clusters) describe the physical neighbourhood of individual gene copies. [ATB](genomes.md#gecco-predictions) reports predicted regions for the two batches covered by our Bakta archives. [MIBiG](specialist.md#mibig-and-compound-activity) links experimentally characterised clusters to compounds and published measurements of their activity.

For a broader survey of habitats, [Logan](logan.md) extends coverage to mixed samples in which the organism contributing a gene may be unknown. The [gut catalogues](gut.md) provide more precise information about host and sampling site. For isolates with clinical measurements, the [EMBL-EBI AMR Portal](specialist.md) also records how laboratories interpreted their observations.

We consider only sources available without personal credentials. Each entry gives the terms for the relevant files where we could establish them. We exclude products with restricted reuse and flag those whose terms remain unclear.
## Comparing gene catalogues
In the pig gut study, changing the clustering criterion altered the number of entries by a factor of almost seven for the same material. Differences of this magnitude complicate comparisons of gene richness across habitats.

| Collection | Material sampled | What the authors counted |
| --- | --- | --- |
| [GMGC](metagenomes.md#global-microbial-gene-catalogue) | 13,174 metagenomes across 14 habitats | 303 million nucleotide clusters and about 32 million protein families |
| [Tibetan Plateau](metagenomes.md#aquatic-habitats-of-the-tibetan-plateau) | 498 aquatic metagenomes | 296 million non-redundant genes, with separate tables for genome membership and UniRef50 annotations |
| [RGMGC](gut.md#ruminant-digestive-tract) | 370 samples across seven ruminant species | About 154 million non-redundant genes across ten parts of the digestive tract |
| [PIGC](gut.md#pig-gut) | 787 pig gut metagenomes | From 7.25 to 48.7 million entries for the same material, depending on the clustering criterion |
| [ICRGGC](gut.md#chicken-gut) | 805 chicken gut metagenomes | About 16.6 million genes and 12,339 reconstructed genomes |
| [Mouse gut](gut.md#mouse-gut) | 184 mice in the study by Xiao and colleagues | About 2.6 million non-redundant genes. The Sanger MGBC counts genomes and species in a separate collection. |

The chicken study offers a small comparison for a laptop. The authors deposited the gene catalogue and the reconstructed genomes separately under CC BY 4.0. A useful first measurement is the proportion of gene records that can be traced to a particular locus in an assembly. The remaining records may still provide evidence of an association with the host.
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

The [comparison by collection year](sampling.md) shows how a requirement for both fields changes the composition of a study.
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
## Storage on a laptop
The products below compete for space on the same 6 TB USB disk as the ATB archives. The sizes refer to compressed downloads, except where the source gives only a file size.

| Collection | Material | Size | Basis |
| --- | --- | ---: | --- |
| [OMDB](metagenomes.md#ocean-microbiomics-database) | Links between genomes, samples and studies | 8 MB | Independent inventory |
| [Forde group](genomes.md#forde-group-metadata) | Metadata for the full ATB 202408 collection | 12.1 MB | Measured here |
| [GEM](metagenomes.md) | Metadata for reconstructed genomes from several environments | 12.4 MB | Independent inventory |
| [ICRGGC](gut.md#chicken-gut) | Gene catalogue and genome collection, respectively | 4.3 and 7.8 GB | Independent inventory |
| [Microbiome Datahub](metagenomes.md#microbiome-datahub) | Links between proteins and assemblies | 7 GB | Independent inventory |
| [Logan v1.2](logan.md) | Run inventory with SRA metadata | 11 GB | Authors |
| [Microbiome Datahub](metagenomes.md#microbiome-datahub) | Predicted proteins | 79 GB | Independent inventory |
| [ATB 0.2](genomes.md) | Assemblies grouped for compression | 89 GB | Authors |
| [HRGM2](gut.md) | Gut genomes before dereplication | 179 GB | Independent inventory |
| [Logan50](logan.md) | Representatives and one direction of the membership tables | 1.40 TB | Calculated from published sizes |
| [ATB 0.2 and 2024-08](genomes.md) | Bakta annotations | 1.6 TB | Authors |
| [mOTUs DB 4.0](metagenomes.md) | Genome archive | 2.7 TB | Independent inventory |
| [Logan v1.2](logan.md) | All contigs | 684 TB | Authors |

The three smallest tables together occupy about 33 MB. They cover distinct parts of the proposed catalogue. OMDB links genomes to sampling events, the Forde group supplies country and year for isolates, and GEM describes habitat and genome quality.

The ATB annotations and the smaller Logan50 selection together occupy about 3 TB. A second copy of both during conversion would approach the nominal capacity of the disk, even before allowing for the assemblies and the catalogue itself.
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

[Speth et al. (2025)](https://doi.org/10.1093/bioadv/vbaf280) brought several of these sources together in [GlobDB](https://globdb.org/). The [Phylogenize2 authors](https://github.com/pbradleylab/phylogenize/blob/cfb73417131e7f06f8cb3b243ee4c838f93a5018/README.md) list 306,261 species in their [derived reference for GlobDB 226](https://doi.org/10.5281/zenodo.19607691), including material from GTDB, mOTUs, SPIRE, GEM, HRGM2 and several MGnify catalogues. The derived tables are available in bulk on Zenodo. Reuse terms for the combined inputs remain unclear.

A species representative may lack a family found in other isolates of the same species. Where the assembly accessions overlap, we can measure how often a family would disappear from a survey based on GlobDB representatives. This comparison requires both the representative’s identity and the membership of its species cluster.
## Sources and limits
We consulted project documentation and public inventories up to 15 December 2026, including the [independent inventory of metagenomic collections](https://github.com/inspirewind/awesome-mag/tree/de1ab0cbaa0ad7e9a260be6aeacb70cf5479dac5/sources). This selective review reports published sizes and access routes. We checked the Forde table and the small examples directly. Bulk transfers of assemblies and annotations remain untested.

The examples use Python 3 with the standard library or Bash with curl and standard Unix utilities.
## Applications to the catalogue and phylogenomics
Two families may occur in equally many ATB assemblies. One may be confined to a few intensively sampled species and the other distributed across many genera. For each family we would report the number of species represented alongside the number of assemblies. Assemblies identical across the selected families can share a catalogue entry while retaining each specimen’s date, location and source, including conflicting descriptions.

[guenomu](https://github.com/leomrtns/guenomu/tree/033bd1c94db14ef17e547c5f4d2ddc9305e919ac) can estimate the support for relationships among species shared by the two groups of families. In the [hierarchical Bayesian model of de Oliveira Martins, Mallo and Posada (2016)](https://doi.org/10.1093/sysbio/syu082), each family can have its own set of species and several copies per species. Each tip in the published gene trees needs a species assignment.

[genefam-dist](https://github.com/leomrtns/genefam-dist/tree/a49679cbc10c28843ddb285f3e58caa86466072b) can identify families whose gene trees distinguish alternative placements of a lineage. The *tree signal* of a family is a vector of scores relative to a common set of reference trees. Small distances to every reference may reflect sparse sampling of the taxa on which the trees disagree.

[ASTRAL-Pro](https://github.com/chaoszhang/A-pro) and [ASTRAL-Pro 2](https://doi.org/10.1093/bioinformatics/btac620) consider sets of four species in the presence of paralogy. A family with thousands of copies confined to three species contributes no such comparison.
