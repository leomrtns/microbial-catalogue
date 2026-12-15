# Microbial databases
For a catalogue that retains differences among bacterial isolates, we would keep AllTheBacteria (ATB) as the starting collection. Three other projects have already done some of the work we envisaged. The Forde group curated country and year for the two releases of interest. WhatsGNU-ATB catalogued exact protein sequences and their distribution among assemblies. The EMBL-EBI AMR Portal relates a subset of the assemblies to observations of antimicrobial susceptibility.

The strongest reason to look beyond ATB is the range of environments in which we might find a family. Logan includes sequencing runs from mixed communities as well as isolates. SPIRE and Metalog offer more information about the samples behind many metagenomes. Which resource we prefer depends on whether we want to attribute an observation to a genome or to the material collected at a particular place and time.
## Guide to the review
| Question | Where to look |
| --- | --- |
| How many of our assemblies have a country and a year? | The counts below come from the full Forde group table. |
| Which other databases contain the same isolates? | [Genome collections](genomes.md) covers the origins of ATB and BakRep, the ATB derivatives, GenBank, RefSeq, GTDB and curated isolate records. |
| Could Logan replace the assemblies or the protein catalogue? | [Logan and Logan50](logan.md) compares releases, the protein clusters and the space needed for their membership tables. |
| Which records link a gene or a reconstructed genome to its environment? | [Metagenomes and their environments](metagenomes.md) covers SPIRE, Metalog, MGnify, gcMeta, GEM, mOTUs, DeepOmics, GMGC and community profiles. |
| How much within-species variation survives selection? | [Human gut collections](gut.md) compares UHGG, HRGM, HumGut and cultured isolates. It also covers the wider proGenomes collection and Phylogenize2. |
| Can two genomes share a family profile yet differ in their paralogues? | [Protein families and orthology](families.md) considers what UniRef, Bakta, OMA, eggNOG and BUSCO record. |
| How do clinical observations, names and sequences relate to one another? | [Clinical and specialist resources](specialist.md) covers CABBAGE, the AMR Portal, reference databases and software, plasmid collections and compounds. |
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

Except for the Forde group table, file sizes and counts describe published releases or estimates derived from them. We did not test the other bulk transfers. Public browsing, permission to download and permission to redistribute a collection are separate matters. Where the only licence we found concerned software, we have left the rights to the underlying records open.
