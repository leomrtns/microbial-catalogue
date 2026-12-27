# Gut collections across hosts
The anatomical site of sampling can be as important as the host species. A comparison of faecal samples from humans and pigs holds the type of material broadly constant. A comparison with the rumen of cattle changes both the host and the material.

The human gut catalogue HRGM2 includes genomes excluded during dereplication. In the chicken gut catalogue ICRGGC the authors deposited the genes and the reconstructed genomes separately. These two collections let us examine how the choice of representative and the recovery of individual genomes affect the diversity of families we observe.
## Human gut collections
How many of the organisms detected in a stool sample have we grown in culture? To answer this question we need to distinguish genomes reconstructed from mixed samples from those obtained from isolates.
### UHGG and UHGP
[Almeida et al. (2021)](#ref-almeida-2021) combined genomes from isolates with metagenome-assembled genomes (MAGs) in the Unified Human Gastrointestinal Genome collection (UHGG). They reported 204,938 non-redundant genomes in 4,644 species clusters. The companion Unified Human Gastrointestinal Protein catalogue (UHGP) contained more than 170 million protein sequences.

A protein cluster may include several paralogues in one genome. We need the link from each member to its source genome to retain these copies. UHGP and UniRef50 draw on different sets of proteins, so even clusters defined at the same nominal identity can have different members.

MGnify distributes [UHGG v2.0.2](https://www.ebi.ac.uk/metagenomics/genome-catalogues/human-gut-v2-0-2). The [catalogue inventory](https://github.com/inspirewind/awesome-mag/blob/de1ab0cbaa0ad7e9a260be6aeacb70cf5479dac5/sources/mgnify/notes.md) lists 289,232 genomes before clustering and 4,744 species representatives. The [release directory](https://ftp.ebi.ac.uk/pub/databases/metagenomics/mgnify_genomes/human-gut/v2.0.2/) includes the metadata table `genomes-all_metadata.tsv` and a guide to the bulk files. MGnify offers [anonymous access](https://github.com/inspirewind/awesome-mag/blob/de1ab0cbaa0ad7e9a260be6aeacb70cf5479dac5/sources/mgnify/metadata.yaml) under EMBL-EBI terms, subject to any conditions imposed by contributors. [Gurbich et al. (2023)](#ref-gurbich-2023) describe the collection structure.
### HRGM
[Kim et al. (2021)](#ref-kim-2021) supplemented UHGG with 29,082 genomes from Korea, India and Japan in the Human Reference Gut Microbiome catalogue. For [HRGM2](https://www.decodebiome.org/HRGM/), [Ma et al. (2026)](#ref-ma-2026) selected near-complete genomes from 41 countries. They defined species clusters at 95% average nucleotide identity and grouped similar genomes within species. Members of either group can differ across the gene families of interest here.

The [metadata deposit](https://doi.org/10.5281/zenodo.19480672) includes the 75,421 genomes excluded during dereplication. Separate tables give species cluster membership and GTDB taxonomic assignments.

<figure class="comparison">
<figcaption>HRGM2 genomes retained and compressed archive sizes</figcaption>
<div style="--share: 100.000%"><span>Before dereplication (179 GB)</span> <strong>230,632</strong></div>
<div style="--share: 67.298%"><span>After dereplication (114 GB)</span> <strong>155,211</strong></div>
<div style="--share: 2.092%"><span>One per species (3.5 GB)</span> <strong>4,824</strong></div>
</figure>

One representative per species retains 2.1% of the original genomes. The bars show counts from the [HRGM2 authors’ inventory](https://github.com/netbiolab/HRGM2/blob/8a2c87da2be56305f60a07fa480249e01bde06ee/DATA.md), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The approximate sizes are from an [independent inventory](https://github.com/inspirewind/awesome-mag/blob/de1ab0cbaa0ad7e9a260be6aeacb70cf5479dac5/sources/hrgm/download.md).

The [pangenome archive](https://github.com/netbiolab/HRGM2/blob/8a2c87da2be56305f60a07fa480249e01bde06ee/DATA.md#pangenomes) occupies about 395 GB. For the 2,639 species with multiple retained genomes, the authors provide the Panaroo graph and both forms of the presence table. The binary table records which genomes contain each family. The accompanying table preserves gene identifiers, so we can distinguish repeated occurrences in a genome. For the remaining 2,185 species, the authors used the only genome available as the reference.

The protein catalogue includes membership tables at 100%, 95%, 90%, 70% and 50% identity. These are particularly relevant to families with paralogues, since the authors filtered families with frequent paralogues from their [taxonomic markers](https://github.com/netbiolab/HRGM2/blob/8a2c87da2be56305f60a07fa480249e01bde06ee/README.md).

The [access inventory](https://github.com/inspirewind/awesome-mag/blob/de1ab0cbaa0ad7e9a260be6aeacb70cf5479dac5/sources/hrgm/metadata.yaml) reports anonymous access to the project archives and CC0 for the Zenodo data.
### HumGut
[Hiseni et al. (2021)](#ref-hiseni-2021) ranked genomes by prevalence in healthy human guts. [HumGut2](https://github.com/larssnip/HumGut/blob/843961a1983e171ab7e71c3a6be2416f6db00aee/README.md) includes 31,225 representatives from RefSeq and UHGG at 97.5% whole-genome identity. A public archive of about 18 GB accompanies a table of cluster membership at 97.5% and 95%. In the table, `prevalence_score` is mean identity across 3,534 metagenomes and `metagenomes_present` counts detections. GTDB taxon numbers are local to HumGut. Anonymous bulk access and reuse terms for HumGut2 remain unconfirmed.

[Camargo et al. (2025, preprint)](#ref-camargo-2025) reused HumGut as a bacterial reference for the [Unified Human Gut Virome](https://github.com/snayfach/UHGV/blob/78c7906660402fca85b2248ca2d8b6442e5d1c69/README.md). Its 873,995 viral genomes form 168,536 species-level groups. A bacterial association inferred in this collection may thus depend on an existing HumGut record. The [Zenodo deposit](https://doi.org/10.5281/zenodo.17402089) is [public under CC BY 4.0](https://github.com/inspirewind/awesome-mag/blob/de1ab0cbaa0ad7e9a260be6aeacb70cf5479dac5/sources/uhgv/metadata.yaml).
### HiBC
In the [Human Intestinal Bacteria Collection](https://hibc.rwth-aachen.de/) ([Hitch et al., 2025](#ref-hitch-2025)), a StrainInfo DOI links designations for the same cultured isolate across collections. The [portal](https://github.com/ClavelLab/hibc/blob/131ad93ed0e6ddec076bf2635dd4bd31000911da/app/app.R) lists separate public Zenodo deposits for [metadata](https://doi.org/10.5281/zenodo.15282166), including assembly checksums, and [genome assemblies](https://doi.org/10.5281/zenodo.12755497). We could not confirm anonymous access or redistribution rights for both deposits.
## proGenomes and habitat labels
[Fullam et al. (2026)](#ref-fullam-2026) describe about two million genomes in [proGenomes4](https://progenomes.embl.de/). The [catalogue of downloads](https://github.com/BigDataBiology/progenomes-cli/blob/ab59d699d9286e6c55455833e0b8c23e03d839c2/progenomes/download.py) lists representatives and their functional annotations alongside cluster membership. The [host-associated subset](https://github.com/deepomicslab/LocalHGT/blob/b7b1a69a8cd027ee6aa410091464b5c849934e6e/README.md) of proGenomes3 ([Fullam et al., 2023](#ref-fullam-2023)) extends beyond the human intestine. We could not identify a separate release under **proGenomes.Gut**. Anonymous bulk access and redistribution terms for proGenomes remain unverified.

The [Unified Human Bacteriome Database](https://github.com/UHVDB/uhbdb_toolkit/blob/8046eb81ed9163616410ecbf636274ebe008e449/README.md) illustrates the ambiguity of the label ‘human-associated’. The authors refer both to isolates selected by genus and to MAGs recovered from human environments. Their March 2026 inventory lists 1,001,767 sequences but gives neither a bulk link nor data terms. An association assigned by genus alone would be too broad for comparisons between body sites.
## Other hosts and body sites
Comparing human faeces with the contents of the bovine rumen changes both host and anatomical site. The sampling design of [RGMGC](gut.md#ruminant-digestive-tract) allows us to separate these effects within ruminants.
### Oral and intestinal samples
Differences between host species can be difficult to separate from differences between sampling sites. Even within one host, an oral sample gives a different view of the microbiome from a faecal sample.
#### Human oral microbiome
[Cha et al. (2025)](#ref-cha-2025) retained 72,641 genomes from 3,426 species in the [Human Reference Oral Microbiome](https://www.decodebiome.org/HROM/). The [HROM inventory](https://github.com/inspirewind/awesome-mag/blob/de1ab0cbaa0ad7e9a260be6aeacb70cf5479dac5/sources/hrom/metadata.yaml) records anonymous access with unspecified redistribution terms. The [archive sizes](https://github.com/inspirewind/awesome-mag/blob/de1ab0cbaa0ad7e9a260be6aeacb70cf5479dac5/sources/hrom/download.md) illustrate the cost of retaining membership information. At 50% identity the HROP protein representatives occupy about 522 MB, whereas the cluster table occupies 5.8 GB.
#### Mouse gut
[Xiao et al. (2015)](#ref-xiao-2015) catalogued about 2.6 million non-redundant microbial genes from 184 mice. For comparisons of gene function across hosts, [Beresford-Jones et al. (2022)](#ref-beresford-jones-2022) grouped 26,640 isolate genomes and MAGs into 1,094 species in the Sanger [Mouse Gastrointestinal Bacteria Catalogue (MGBC)](https://www.sanger.ac.uk/data/mouse-gastrointestinal-bacteria-catalogue/). Anonymous bulk access and reuse terms remain unconfirmed for both collections.

For the [Mouse Reference Gut Microbiome](https://www.decodebiome.org/MRGM/), [Kim et al. (2024)](#ref-kim-2024) report 42,245 non-redundant genomes in 1,524 species. An [independent inventory](https://github.com/inspirewind/awesome-mag/blob/de1ab0cbaa0ad7e9a260be6aeacb70cf5479dac5/sources/mrgm/metadata.yaml) lists a 43 GB archive of 55,893 genomes before dereplication and separate protein cluster tables. Access is anonymous and data terms unspecified.

[MGnify](https://www.ebi.ac.uk/metagenomics/genome-catalogues/mouse-gut-v1-0) lists 112,951 mouse gut genomes and [2,847 species representatives](https://github.com/inspirewind/awesome-mag/blob/de1ab0cbaa0ad7e9a260be6aeacb70cf5479dac5/sources/mgnify/notes.md). The overlap among collections remains uncertain. Where available, breeding facility and diet help distinguish differences among colonies from those associated with host genotype.
#### Pig gut
[Xiao et al. (2016)](#ref-xiao-2016) reported about 7.7 million non-redundant genes from 287 pigs in China, Denmark and France. [Chen et al. (2021)](#ref-chen-2021) incorporated these data alongside 500 new samples from eight countries in the Pig Integrated Gene Catalog (PIGC). For the same 787 metagenomes the [published counts](https://github.com/inspirewind/awesome-mag/blob/de1ab0cbaa0ad7e9a260be6aeacb70cf5479dac5/sources/pigc/notes.md) range from 48.7 million entries in PIGC100 to 17.2 million in PIGC90 and 7.25 million in PIGC50.

Chen and colleagues reported 6,339 non-redundant MAGs in 2,673 species-level groups. The [CNGB project](https://doi.org/10.26036/CNP0000824) lists 6,347 assemblies in its [public bulk manifest](https://github.com/inspirewind/awesome-mag/blob/de1ab0cbaa0ad7e9a260be6aeacb70cf5479dac5/sources/pigc/metadata.yaml). The exact overlap with the published set, redistribution terms and anonymous access to all three gene catalogues remain unclear. [MGnify](https://www.ebi.ac.uk/metagenomics/genome-catalogues/pig-gut-v1-0) distributes 3,972 pig gut genomes, including 1,376 representatives.
#### Chicken gut
[Feng et al. (2021)](#ref-feng-2021) combined 799 public faecal metagenomes with six new ones in the [Integrated Chicken Reference Genomes and Gene Catalog (ICRGGC)](https://nmdc.cn/icrggc/). They reported 16,565,684 genes and 12,339 MAGs representing 1,978 species. The [gene catalogue](https://doi.org/10.6084/m9.figshare.15911964) and [genome assemblies](https://doi.org/10.6084/m9.figshare.15982089) are available separately on Figshare.

The [inventory](https://github.com/inspirewind/awesome-mag/blob/de1ab0cbaa0ad7e9a260be6aeacb70cf5479dac5/sources/icrggc/metadata.yaml) reports CC BY 4.0 for both deposits and bulk downloads of about 4.3 and 7.8 GB respectively. The National Microbiology Data Center also distributes a table of relative abundance under less clear terms. That table describes the distribution of genes across samples. Copy number within individual genomes requires the corresponding links from genes to MAGs.
### Ruminants
In ruminants we can compare the inhabitants of successive digestive compartments. A record that identifies the host alone leaves the compartment uncertain.
#### Cattle rumen
For the second release of Rumen Uncultured Genomes (RUG2), [Stewart et al. (2019)](#ref-stewart-2019) reported 4,941 MAGs from 283 cattle. They reused material from an earlier study of 913 genomes ([Stewart et al., 2018](#ref-stewart-2018)).

The [authors' inventory](https://github.com/vetgenomics/vetgenomics.github.io/blob/c41fc36f1cdd111da1bf896c070c5aeb34003240/metagenomics/stewart2019/index.md) lists 288 primary metagenome assemblies and 20,567 candidate bins. The European Nucleotide Archive distributes assemblies publicly, including candidates outside the published selection. The separate [Edinburgh DataShare deposit](https://doi.org/10.7488/ds/2470) of protein predictions and annotations is [restricted to non-commercial reuse](https://github.com/inspirewind/awesome-mag/blob/de1ab0cbaa0ad7e9a260be6aeacb70cf5479dac5/sources/rug2/metadata.yaml) under CC BY-NC 4.0.

The [assembly records](inventories.md#cattle-rumen) illustrate why the number of assemblies cannot be taken as the number of animals. A sample can contribute both to a separate assembly and to a joint assembly of material from several animals.
#### Ruminant digestive tract
[Xie et al. (2021)](#ref-xie-2021) collected 370 samples from ten regions of the digestive tract across seven ruminant species (correction by [Xie et al., 2022](#ref-xie-2022)). Their [RGMGC collection](https://rummeta.njau.edu.cn/) comprises approximately 154 million non-redundant genes and 10,373 non-redundant MAGs. Multiple samples from one animal allow comparisons between anatomical sites within the same host. The site association can be preserved even for genes of uncertain taxonomic origin.

The [archive inventory](https://github.com/inspirewind/awesome-mag/blob/de1ab0cbaa0ad7e9a260be6aeacb70cf5479dac5/sources/rgmgc/notes.md) lists public nucleotide and protein catalogues alongside separate deposits for assemblies and [predicted proteins](https://doi.org/10.6084/m9.figshare.14176574). Redistribution terms for these files remain uncertain.
#### Sheep and goats
[Zhang et al. (2024)](#ref-zhang-2024) collected 210 faecal samples from sheep and 110 from goats across 32 farms. They reported more than 162 million non-redundant genes in sheep and 82 million in goats, with about 49 million shared. Apparent host specificity could partly reflect uneven sampling or differences in husbandry between farms. The [inventory](https://github.com/inspirewind/awesome-mag/blob/de1ab0cbaa0ad7e9a260be6aeacb70cf5479dac5/sources/meta320/metadata.yaml) lists public reads and openly licensed supplementary tables for 5,810 MAGs. Bulk access to both complete gene sets remains unverified.
### Gene associations with habitat
Building on [Bradley et al. (2018)](#ref-bradley-2018), the authors of [Phylogenize2](https://github.com/pbradleylab/phylogenize/blob/cfb73417131e7f06f8cb3b243ee4c838f93a5018/README.md) relate species occurrence to pangenome content while accounting for shared ancestry. Their [human gut reference](https://zenodo.org/records/18706603) covers 3,445 species from MGnify. The authors matched proteins against UniRef50 and UHGP, among other sources. A family attributed to a sample from the pangenome of a resident species may be absent from the particular strain sampled there.
## Applications to the catalogue and phylogenomics
In the 2,639 HRGM2 species with several genomes, we can measure how often a family occurs in other strains but is missing from the representative. In a comparison between host species, such an omission could make a widespread family appear specific to one host.

[guenomu](https://github.com/leomrtns/guenomu/tree/033bd1c94db14ef17e547c5f4d2ddc9305e919ac) can estimate posterior support for a clade across published collections of gene trees that use different representatives of the same bacterial species. Comparing families with similar taxon coverage would help isolate the effect of strain choice.

[genefam-dist](https://github.com/leomrtns/genefam-dist/tree/a49679cbc10c28843ddb285f3e58caa86466072b) can show which families change their relative distances to the same reference trees across those collections. The HRGM2 membership tables would help distinguish a change in strain from the loss of a species when an entire family is missing from the selected strain.

ASTRAL-Pro ([Zhang et al., 2020](#ref-zhang-2020)) estimates a species tree from relationships among groups of four species in gene trees with multiple copies. Agreement with guenomu on a particular branch would indicate that the relationship persists under two different ways of summarising the same families.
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
