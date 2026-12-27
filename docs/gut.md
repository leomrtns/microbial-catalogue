# Gut collections across hosts
When we compare the microorganisms that inhabit the digestive tract, how much of the difference between communities can we attribute to the species of the host? If we compare faecal samples from humans and pigs, the type of material is broadly similar. If we compare either set with samples from the rumen of cattle, we change both the host and the anatomical site. The rumen is the first compartment of the ruminant stomach.

Even for samples taken from comparable sites, the choice of genomes to represent each host matters. In the human gut catalogue HRGM2 we can examine the genomes that the authors set aside when choosing one representative from each group of similar genomes. This process is called *dereplication*. For the chicken gut catalogue ICRGGC, the authors deposited the genes and the reconstructed genomes separately. These collections offer two ways to investigate an apparent association between a gene family and a host. Would the association persist if we included the genomes set aside during dereplication? Would it persist if we included genes that the authors detected in the sample but could not assign to a genome?
## Human gut collections
How many of the organisms detected in a stool sample have researchers grown in culture? To answer this question we need to distinguish genomes reconstructed from mixed samples from those obtained from isolates.
### UHGG and UHGP
[Almeida et al. (2021)](#ref-almeida-2021) combined genomes from isolates with genomes reconstructed from mixed samples, called metagenome-assembled genomes (MAGs). In the Unified Human Gastrointestinal Genome collection (UHGG) they reported 204,938 non-redundant genomes in 4,644 species clusters. In the companion Unified Human Gastrointestinal Protein catalogue (UHGP) they reported more than 170 million protein sequences.

Several members of a protein cluster may come from the same genome. They may be paralogues, copies related by a gene duplication. To recognise these copies, we need to know which genome each member came from. The curators of UHGP and UniRef50 started from different sets of proteins. Even where they chose the same percentage of sequence identity as the threshold for forming clusters, the resulting clusters may differ in membership.

The MGnify team distributes [UHGG v2.0.2](https://www.ebi.ac.uk/metagenomics/genome-catalogues/human-gut-v2-0-2). According to the [catalogue inventory](https://github.com/inspirewind/awesome-mag/blob/de1ab0cbaa0ad7e9a260be6aeacb70cf5479dac5/sources/mgnify/notes.md), the team started from 289,232 genomes and selected 4,744 species representatives. In the [release directory](https://ftp.ebi.ac.uk/pub/databases/metagenomics/mgnify_genomes/human-gut/v2.0.2/) readers can find the metadata table `genomes-all_metadata.tsv` and a guide to the bulk files. The team offers [anonymous access](https://github.com/inspirewind/awesome-mag/blob/de1ab0cbaa0ad7e9a260be6aeacb70cf5479dac5/sources/mgnify/metadata.yaml) under the terms of the European Bioinformatics Institute (EMBL-EBI) and any conditions imposed by contributors. [Gurbich et al. (2023)](#ref-gurbich-2023) describe how the collection is organised.
### HRGM
For the Human Reference Gut Microbiome catalogue (HRGM), [Kim et al. (2021)](#ref-kim-2021) supplemented UHGG with 29,082 genomes from Korea, India and Japan. For [HRGM2](https://www.decodebiome.org/HRGM/), [Ma et al. (2026)](#ref-ma-2026) selected near-complete genomes from 41 countries. They grouped genomes into species clusters at 95% average nucleotide identity, a measure of the similarity of the DNA in corresponding regions of two genomes. Within each species they further grouped similar genomes. Even members of these narrower groups can differ in which gene families they carry.

In the [metadata deposit](https://doi.org/10.5281/zenodo.19480672) the authors included records of the 75,421 genomes they excluded during dereplication. In separate tables we can find the members of each species cluster and the taxonomic assignments according to the Genome Taxonomy Database (GTDB).

<figure class="comparison">
<figcaption>HRGM2 genomes retained and compressed archive sizes</figcaption>
<div style="--share: 100.000%"><span>Before dereplication (179 GB)</span> <strong>230,632</strong></div>
<div style="--share: 67.298%"><span>After dereplication (114 GB)</span> <strong>155,211</strong></div>
<div style="--share: 2.092%"><span>One per species (3.5 GB)</span> <strong>4,824</strong></div>
</figure>

With one representative per species we retain 2.1% of the original genomes. The bars represent counts from the [HRGM2 authors’ inventory](https://github.com/netbiolab/HRGM2/blob/8a2c87da2be56305f60a07fa480249e01bde06ee/DATA.md), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The approximate archive sizes come from an [independent inventory](https://github.com/inspirewind/awesome-mag/blob/de1ab0cbaa0ad7e9a260be6aeacb70cf5479dac5/sources/hrgm/download.md).

For the 2,639 species with several genomes after dereplication, we can examine the pangenome, the genetic material found across the genomes of each species. The [pangenome archive](https://github.com/netbiolab/HRGM2/blob/8a2c87da2be56305f60a07fa480249e01bde06ee/DATA.md#pangenomes) occupies about 395 GB. For each of these species the authors provide a graph of gene families and their neighbours, constructed with Panaroo, and two versions of a table of family membership.

In the binary version, we can see whether each genome contains a member of a particular family. In the other version, we can distinguish repeated occurrences in a genome by their gene identifiers. For each of the remaining 2,185 species the authors used the only genome available as the reference.

In the protein catalogue the authors list the members of clusters defined at 100%, 95%, 90%, 70% and 50% sequence identity. These lists are particularly useful if we are interested in paralogues. The authors excluded families in which paralogues were frequent when they chose their [taxonomic markers](https://github.com/netbiolab/HRGM2/blob/8a2c87da2be56305f60a07fa480249e01bde06ee/README.md), the genes used to distinguish taxa.

According to the [access inventory](https://github.com/inspirewind/awesome-mag/blob/de1ab0cbaa0ad7e9a260be6aeacb70cf5479dac5/sources/hrgm/metadata.yaml), users can obtain the project archives without registering. The authors made the Zenodo data available under CC0.
### HumGut
[Hiseni et al. (2021)](#ref-hiseni-2021) ranked genomes by their prevalence in the guts of healthy people. For [HumGut2](https://github.com/larssnip/HumGut/blob/843961a1983e171ab7e71c3a6be2416f6db00aee/README.md) the investigators selected 31,225 representatives from RefSeq and UHGG at 97.5% whole-genome identity. A public archive of about 18 GB accompanies a table of cluster membership at 97.5% and 95% identity.

Two fields in this table require care. In `prevalence_score` the authors report mean identity across 3,534 metagenomes. To find the number of metagenomes in which a genome was detected we need `metagenomes_present`. The numbers used for GTDB taxa are specific to HumGut. The conditions for bulk access without registration and for reuse of HumGut2 remain unclear.

[Camargo et al. (2025, preprint)](#ref-camargo-2025) used HumGut as a bacterial reference for the [Unified Human Gut Virome](https://github.com/snayfach/UHGV/blob/78c7906660402fca85b2248ca2d8b6442e5d1c69/README.md). They assigned 873,995 viral genomes to 168,536 groups at species level. Inferences about the association between a virus and a bacterium may therefore depend on the bacterial records already in HumGut. The [Zenodo deposit](https://doi.org/10.5281/zenodo.17402089) is [public under CC BY 4.0](https://github.com/inspirewind/awesome-mag/blob/de1ab0cbaa0ad7e9a260be6aeacb70cf5479dac5/sources/uhgv/metadata.yaml).
### HiBC
For isolates in the [Human Intestinal Bacteria Collection](https://hibc.rwth-aachen.de/) (HiBC, [Hitch et al., 2025](#ref-hitch-2025)), we can look up the digital object identifier (DOI) assigned by StrainInfo. We can then find the names under which researchers deposited the same isolate in different culture collections. On the [portal](https://github.com/ClavelLab/hibc/blob/131ad93ed0e6ddec076bf2635dd4bd31000911da/app/app.R) the authors list separate public Zenodo deposits for the [metadata](https://doi.org/10.5281/zenodo.15282166), including assembly checksums, and the [genome assemblies](https://doi.org/10.5281/zenodo.12755497). Whether both deposits can be accessed anonymously and redistributed remains uncertain.
## proGenomes and habitat labels
[Fullam et al. (2026)](#ref-fullam-2026) describe about two million genomes in [proGenomes4](https://progenomes.embl.de/). In the [catalogue of downloads](https://github.com/BigDataBiology/progenomes-cli/blob/ab59d699d9286e6c55455833e0b8c23e03d839c2/progenomes/download.py) readers can find the representatives, their functional annotations and the members of their clusters. The [host-associated subset](https://github.com/deepomicslab/LocalHGT/blob/b7b1a69a8cd027ee6aa410091464b5c849934e6e/README.md) of proGenomes3 ([Fullam et al., 2023](#ref-fullam-2023)) also includes material from outside the human intestine. A separate release under the name **proGenomes.Gut** remains unconfirmed. The requirements for anonymous bulk access to proGenomes and the terms for redistribution are also unclear.

What do curators mean by ‘human-associated’? In the [Unified Human Bacteriome Database](https://github.com/UHVDB/uhbdb_toolkit/blob/8046eb81ed9163616410ecbf636274ebe008e449/README.md) the authors refer both to isolates selected by genus and to MAGs reconstructed from samples taken in human environments. We could not infer the body site of an isolate from its genus alone. In their March 2026 inventory the authors list 1,001,767 sequences without specifying terms of reuse or giving a link for bulk access.
## Other hosts and body sites
We can begin to separate the effects of host species and anatomical site by comparing several regions of the digestive tract in different host species. For ruminants this comparison is possible in [RGMGC](gut.md#ruminant-digestive-tract), a catalogue of genes and genomes from the digestive tract.
### Oral and intestinal samples
Even within one host, an oral sample and a faecal sample represent different microbial communities. If we have material from only one site for each host species and the sites differ between species, we cannot tell how much of the difference between communities is associated with the host.
#### Human oral microbiome
[Cha et al. (2025)](#ref-cha-2025) retained 72,641 genomes from 3,426 species in the [Human Reference Oral Microbiome](https://www.decodebiome.org/HROM/) (HROM). According to the [HROM inventory](https://github.com/inspirewind/awesome-mag/blob/de1ab0cbaa0ad7e9a260be6aeacb70cf5479dac5/sources/hrom/metadata.yaml), access is anonymous. The authors do not specify terms for redistribution.

How much space would we need to keep a record of cluster membership? The authors report the [archive sizes](https://github.com/inspirewind/awesome-mag/blob/de1ab0cbaa0ad7e9a260be6aeacb70cf5479dac5/sources/hrom/download.md) for the accompanying protein collection (HROP). At 50% identity, the representatives occupy about 522 MB. The table relating proteins to those representatives occupies 5.8 GB.
#### Mouse gut
[Xiao et al. (2015)](#ref-xiao-2015) catalogued about 2.6 million non-redundant microbial genes from 184 mice. To compare gene function across hosts, [Beresford-Jones et al. (2022)](#ref-beresford-jones-2022) grouped 26,640 isolate genomes and MAGs into 1,094 species in the Sanger [Mouse Gastrointestinal Bacteria Catalogue (MGBC)](https://www.sanger.ac.uk/data/mouse-gastrointestinal-bacteria-catalogue/). For both collections it is unclear whether readers can obtain the data in bulk without registration and under what terms they can reuse them.

For the [Mouse Reference Gut Microbiome](https://www.decodebiome.org/MRGM/), [Kim et al. (2024)](#ref-kim-2024) report 42,245 non-redundant genomes in 1,524 species. According to an [independent inventory](https://github.com/inspirewind/awesome-mag/blob/de1ab0cbaa0ad7e9a260be6aeacb70cf5479dac5/sources/mrgm/metadata.yaml), readers can obtain a 43 GB archive of the 55,893 genomes available before dereplication and separate tables of protein clusters. Access is anonymous. The terms of reuse are unspecified.

At [MGnify](https://www.ebi.ac.uk/metagenomics/genome-catalogues/mouse-gut-v1-0) the curators list 112,951 mouse gut genomes and [2,847 species representatives](https://github.com/inspirewind/awesome-mag/blob/de1ab0cbaa0ad7e9a260be6aeacb70cf5479dac5/sources/mgnify/notes.md). How much the collections overlap remains uncertain. Where investigators recorded the breeding facility and diet of the mice, we can use that information to help distinguish differences among colonies from those associated with the genotype of the host.
#### Pig gut
[Xiao et al. (2016)](#ref-xiao-2016) reported about 7.7 million non-redundant genes from 287 pigs in China, Denmark and France. For the Pig Integrated Gene Catalog (PIGC), [Chen et al. (2021)](#ref-chen-2021) combined these data with 500 new samples from eight countries.

The authors of the PIGC study grouped genes from the same 787 metagenomes at different levels of sequence identity. Their [published counts](https://github.com/inspirewind/awesome-mag/blob/de1ab0cbaa0ad7e9a260be6aeacb70cf5479dac5/sources/pigc/notes.md) range from 48.7 million entries in PIGC100 to 17.2 million in PIGC90 and 7.25 million in PIGC50. The number of entries changes with the clustering criterion even though the samples are the same.

Chen and colleagues reported 6,339 non-redundant MAGs in 2,673 groups at species level. For the [CNGB project](https://doi.org/10.26036/CNP0000824) the depositors list 6,347 assemblies in the [public bulk manifest](https://github.com/inspirewind/awesome-mag/blob/de1ab0cbaa0ad7e9a260be6aeacb70cf5479dac5/sources/pigc/metadata.yaml). We do not know exactly how many of these assemblies belong to the published set. The terms of redistribution and availability of anonymous access to all three gene catalogues also remain unclear. The curators of [MGnify](https://www.ebi.ac.uk/metagenomics/genome-catalogues/pig-gut-v1-0) distribute 3,972 pig gut genomes, including 1,376 representatives.
#### Chicken gut
[Feng et al. (2021)](#ref-feng-2021) combined 799 public faecal metagenomes with six new ones in the [Integrated Chicken Reference Genomes and Gene Catalog (ICRGGC)](https://nmdc.cn/icrggc/). They reported 16,565,684 genes and 12,339 MAGs representing 1,978 species. They deposited the [gene catalogue](https://doi.org/10.6084/m9.figshare.15911964) and [genome assemblies](https://doi.org/10.6084/m9.figshare.15982089) separately on Figshare.

According to the [inventory](https://github.com/inspirewind/awesome-mag/blob/de1ab0cbaa0ad7e9a260be6aeacb70cf5479dac5/sources/icrggc/metadata.yaml), the two deposits are available under CC BY 4.0. The bulk downloads occupy about 4.3 GB for the genes and 7.8 GB for the genomes. The National Microbiology Data Center also distributes a table of relative abundance under less clear terms. From that table we can describe the distribution of genes across samples. To count the copies of a gene in an individual genome, we would need to trace each occurrence to its MAG.
### Ruminants
In ruminants we can compare the microbial communities of successive compartments of the digestive tract. To make this comparison we need to know which compartment the sample came from as well as which animal provided it.
#### Cattle rumen
For the second release of Rumen Uncultured Genomes (RUG2), [Stewart et al. (2019)](#ref-stewart-2019) reported 4,941 MAGs from 283 cattle. They reused material from an earlier study of 913 genomes ([Stewart et al., 2018](#ref-stewart-2018)).

According to the [authors' inventory](https://github.com/vetgenomics/vetgenomics.github.io/blob/c41fc36f1cdd111da1bf896c070c5aeb34003240/metagenomics/stewart2019/index.md), they obtained 288 primary metagenome assemblies and 20,567 candidate bins. A bin is a group of fragments tentatively assigned to one genome. Readers can obtain assemblies from the European Nucleotide Archive, including candidates outside the published selection. The authors made a separate [Edinburgh DataShare deposit](https://doi.org/10.7488/ds/2470) of protein predictions and annotations. Under CC BY-NC 4.0, these files are [restricted to non-commercial reuse](https://github.com/inspirewind/awesome-mag/blob/de1ab0cbaa0ad7e9a260be6aeacb70cf5479dac5/sources/rug2/metadata.yaml).

Why are there more assemblies than animals? In the [assembly records](https://github.com/vetgenomics/vetgenomics.github.io/blob/c41fc36f1cdd111da1bf896c070c5aeb34003240/metagenomics/stewart2019/metagenome_assemblies.md) we can distinguish the assemblies of individual samples from those obtained by assembling material from several animals jointly. The same sample can contribute to both.
#### Ruminant digestive tract
[Xie et al. (2021)](#ref-xie-2021) collected 370 samples from ten regions of the digestive tract across seven ruminant species (correction by [Xie et al., 2022](#ref-xie-2022)). In their [RGMGC collection](https://rummeta.njau.edu.cn/) they report approximately 154 million non-redundant genes and 10,373 non-redundant MAGs. Where the authors took several samples from one animal, we can compare anatomical sites within that host. Even if we cannot assign a gene to a particular organism, we can still identify the site from which it came.

According to the [archive inventory](https://github.com/inspirewind/awesome-mag/blob/de1ab0cbaa0ad7e9a260be6aeacb70cf5479dac5/sources/rgmgc/notes.md), the authors made nucleotide and protein catalogues publicly available and deposited the assemblies and [predicted proteins](https://doi.org/10.6084/m9.figshare.14176574) separately. The terms for redistributing these files remain uncertain.
#### Sheep and goats
[Zhang et al. (2024)](#ref-zhang-2024) collected 210 faecal samples from sheep and 110 from goats across 32 farms. They reported more than 162 million non-redundant genes in sheep and 82 million in goats, with about 49 million shared. A gene apparently confined to one host might have gone undetected in the other because of uneven sampling. Differences in husbandry between farms could also contribute to the apparent specificity.

According to the [inventory](https://github.com/inspirewind/awesome-mag/blob/de1ab0cbaa0ad7e9a260be6aeacb70cf5479dac5/sources/meta320/metadata.yaml), readers can obtain the public reads and openly licensed supplementary tables for 5,810 MAGs. Bulk access to both complete sets of genes remains unconfirmed.
### Gene associations with habitat
Building on [Bradley et al. (2018)](#ref-bradley-2018), the authors of [Phylogenize2](https://github.com/pbradleylab/phylogenize/blob/cfb73417131e7f06f8cb3b243ee4c838f93a5018/README.md) related the habitats in which species occur to the contents of their pangenomes, allowing for their shared ancestry. For their [human gut reference](https://zenodo.org/records/18706603) they used 3,445 species from MGnify. They matched proteins against UniRef50 and UHGP, among other sources. If we infer that a family occurs in a sample because it belongs to the pangenome of a resident species, we may attribute the family to a strain that lacks it.
## Applications to the catalogue and phylogenomics
For each of the 2,639 HRGM2 species with several genomes, we could ask whether a family missing from the representative was present in any of the other strains. By counting such cases among species known to carry the family, we could estimate how often we would miss it if we retained only the representatives. In a comparison across hosts, such an omission could make a widespread family appear specific to one host.

Does the choice of strain affect the relationships we infer among bacterial species? We could use [guenomu](https://github.com/leomrtns/guenomu/tree/033bd1c94db14ef17e547c5f4d2ddc9305e919ac) to compare published collections of gene trees in which different strains represent the same bacterial species. In each case we would estimate the posterior probability of a particular clade. This is the probability, given the gene trees and the model, that the species in question form a group comprising an ancestor and all its descendants. Comparing families in which similar sets of species are represented would help isolate the effect of strain choice.

Using [genefam-dist](https://github.com/leomrtns/genefam-dist/tree/a49679cbc10c28843ddb285f3e58caa86466072b), we could measure how the distances from an individual family tree to the same set of reference trees change across collections. From the HRGM2 membership tables we could distinguish two possibilities. A different strain might represent the same species in a family tree, or the species might be missing altogether because the selected strain lacks the family.

With ASTRAL-Pro ([Zhang et al., 2020](#ref-zhang-2020)) we can estimate a species tree from the relationships among groups of four species in gene trees with multiple copies per species. If we recovered the same branch with ASTRAL-Pro and guenomu, we would have evidence that the relationship persists under two different ways of summarising the same families.
## References
<a id="ref-almeida-2021"></a>Almeida et al. (2021). A unified catalog of 204,938 reference genomes from the human gut microbiome. *Nature Biotechnology 39, 105–114*. [doi:10.1038/s41587-020-0603-3](https://doi.org/10.1038/s41587-020-0603-3)

<a id="ref-beresford-jones-2022"></a>Beresford-Jones et al. (2022). [Mouse Gastrointestinal Bacteria Catalogue]. *Cell Host & Microbe*. [Source](https://pubmed.ncbi.nlm.nih.gov/?term=%22The+Mouse+Gastrointestinal+Bacteria+Catalogue%22)

<a id="ref-bradley-2018"></a>Bradley et al. (2018). Phylogeny-corrected identification of microbial gene families relevant to human gut colonization. *PLOS Computational Biology 14, e1006242*. [doi:10.1371/journal.pcbi.1006242](https://doi.org/10.1371/journal.pcbi.1006242)

<a id="ref-camargo-2025"></a>Camargo et al. (2025). [Unified Human Gut Virome]. *bioRxiv, preprint*. [doi:10.1101/2025.11.01.686033](https://doi.org/10.1101/2025.11.01.686033)

<a id="ref-cha-2025"></a>Cha et al. (2025). [Human Reference Oral Microbiome]. *Cell Host & Microbe*. [doi:10.1016/j.chom.2025.10.013](https://doi.org/10.1016/j.chom.2025.10.013)

<a id="ref-chen-2021"></a>Chen et al. (2021). [Pig gut genes and metagenome-assembled genomes]. *Nature Communications*. [doi:10.1038/s41467-021-21295-0](https://doi.org/10.1038/s41467-021-21295-0)

<a id="ref-feng-2021"></a>Feng et al. (2021). [Integrated chicken gut gene catalogue and reconstructed genomes]. *Communications Biology*. [doi:10.1038/s42003-021-02827-2](https://doi.org/10.1038/s42003-021-02827-2)

<a id="ref-fullam-2023"></a>Fullam et al. (2023). proGenomes3: approaching one million accurately and consistently annotated high-quality prokaryotic genomes. *Nucleic Acids Research 51, D760*. [Source](https://academic.oup.com/nar/article/51/D1/D760/6835361)

<a id="ref-fullam-2026"></a>Fullam et al. (2026). proGenomes4: providing 2 million accurately and consistently annotated high-quality prokaryotic genomes. *Nucleic Acids Research*. [doi:10.1093/nar/gkaf1208](https://doi.org/10.1093/nar/gkaf1208)

<a id="ref-gurbich-2023"></a>Gurbich et al. (2023). [MGnify genome catalogues by biome]. *Journal of Molecular Biology 435, 168016*. [doi:10.1016/j.jmb.2023.168016](https://doi.org/10.1016/j.jmb.2023.168016)

<a id="ref-hiseni-2021"></a>Hiseni et al. (2021). HumGut: a comprehensive human gut prokaryotic genomes collection filtered by metagenome data. *Microbiome*. [Source](https://pubmed.ncbi.nlm.nih.gov/34330336/)

<a id="ref-hitch-2025"></a>Hitch et al. (2025). [Human Intestinal Bacteria Collection]. *Nature Communications*. [doi:10.1038/s41467-025-59229-9](https://doi.org/10.1038/s41467-025-59229-9)

<a id="ref-kim-2021"></a>Kim et al. (2021). [Human Reference Gut Microbiome catalogue and geographic coverage]. *Genome Medicine*. [doi:10.1186/s13073-021-00950-7](https://doi.org/10.1186/s13073-021-00950-7)

<a id="ref-kim-2024"></a>Kim et al. (2024). [Mouse gut microbiome collection]. *Gut Microbes*. [doi:10.1080/19490976.2024.2393791](https://doi.org/10.1080/19490976.2024.2393791)

<a id="ref-ma-2026"></a>Ma et al. (2026). [HRGM2 human gut genomes and pangenomes]. *Nature Microbiology*. [doi:10.1038/s41564-025-02206-1](https://doi.org/10.1038/s41564-025-02206-1)

<a id="ref-stewart-2018"></a>Stewart et al. (2018). Assembly of 913 microbial genomes from metagenomic sequencing of the cow rumen. *Nature Communications 9, 870*. [doi:10.1038/s41467-018-03317-6](https://doi.org/10.1038/s41467-018-03317-6)

<a id="ref-stewart-2019"></a>Stewart et al. (2019). Compendium of 4,941 rumen metagenome-assembled genomes for rumen microbiome biology and enzyme discovery. *Nature Biotechnology 37, 953–961*. [doi:10.1038/s41587-019-0202-3](https://doi.org/10.1038/s41587-019-0202-3)

<a id="ref-xiao-2015"></a>Xiao et al. (2015). A catalog of the mouse gut metagenome. *Nature Biotechnology 33, 1103–1108*. [doi:10.1038/nbt.3353](https://doi.org/10.1038/nbt.3353)

<a id="ref-xiao-2016"></a>Xiao et al. (2016). A reference gene catalogue of the pig gut microbiome. *Nature Microbiology 1, 16161*. [doi:10.1038/nmicrobiol.2016.161](https://doi.org/10.1038/nmicrobiol.2016.161)

<a id="ref-xie-2021"></a>Xie et al. (2021). [Microbial genomes from the digestive tracts of ruminants]. *Microbiome*. [doi:10.1186/s40168-021-01078-x](https://doi.org/10.1186/s40168-021-01078-x)

<a id="ref-xie-2022"></a>Xie et al. (2022). [Correction to the ruminant digestive tract study]. *Microbiome*. [doi:10.1186/s40168-022-01426-5](https://doi.org/10.1186/s40168-022-01426-5)

<a id="ref-zhang-2020"></a>Zhang et al. (2020). ASTRAL-Pro: quartet-based species-tree inference despite paralogy. *Molecular Biology and Evolution 37, 3292–3307*. [doi:10.1093/molbev/msaa139](https://doi.org/10.1093/molbev/msaa139)

<a id="ref-zhang-2024"></a>Zhang et al. (2024). [Gut gene catalogues for sheep and goats]. *Microbiome*. [doi:10.1186/s40168-024-01806-z](https://doi.org/10.1186/s40168-024-01806-z)
