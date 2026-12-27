# Metagenomes and their environments
Two genes found in a sample of seawater may come from different organisms. If the water came from a single sampling event, we can associate both genes with the same place and date. What grounds do we have for assigning them to the same genome?

The metagenome of a sample comprises the genetic material of the organisms present. When researchers sequence this mixture, they recover fragments from many genomes. They can then group fragments that they judge to have come from the same population. The genome reconstructed from such a group of fragments is called a metagenome-assembled genome (MAG).

If fragments from two organisms are assigned to the same MAG, we may overestimate the number of copies of a gene in that genome. The reverse is also possible. During assembly, two closely related paralogues, copies that arose by gene duplication, may be reconstructed as a single copy.

For each MAG we would record which samples the researchers used and retain two estimates. How much of the genome do the authors think they recovered (*completeness*)? How much of the material do they think came from other genomes (*contamination*)?

We may find a gene on a fragment that we cannot assign to any genome. If we know where the sample was collected, we can still include that observation in a geographical survey of the gene family.

This distinction is central to comparisons across environments. In collections of genomes we can ask which genes occur in the same organism. In collections of genes we can examine a wider range of sequences from each site. A third kind of record, a profile of the organisms detected in a sample, helps us ask whether differences in the distribution of a gene might simply reflect differences in the composition of the communities.
## SPIRE and Metalog
To ask where a genome was found, we need to connect the reconstruction to the original sample. In [SPIRE](https://spire.embl.de/) we can trace that connection. In [Metalog](https://metalog.embl.de/) we can compare the investigators’ descriptions of the samples with the terms that curators used to describe them consistently across studies.
### Genomes and samples
[Schmidt et al. (2024)](#ref-schmidt-2024) describe SPIRE. According to the [authors' overview](https://github.com/grp-bork/spire/tree/abd8205caa1003e8bfb6079635891da5250e70bb), the team collected over 100,000 metagenomes from more than 700 studies. For the [public downloads](https://spire.embl.de/downloads) they grouped the assemblies, MAGs and predicted genes by study. The predicted genes are available as both nucleotide and protein sequences.

The compilers of the [release inventory](https://github.com/inspirewind/awesome-mag/tree/de1ab0cbaa0ad7e9a260be6aeacb70cf5479dac5/sources/spire) cite the [project FAQ](https://spire.embl.de/faqs) for the Creative Commons Attribution-ShareAlike licence (CC BY-SA 4.0). A separate release under the name `spire-dev` remains unconfirmed.

Within each study, the [`derived_from_sample` field](https://github.com/grp-bork/spire_contribute/issues/4#issuecomment-1917129411) identifies the sample from which a genome was reconstructed. The same genome may be listed under different genera in two places. For instance, the SPIRE maintainers [explained a discrepancy](https://github.com/grp-bork/spire_contribute/issues/22#issuecomment-4874974692) between the original table and the website. They had used different releases of the Genome Taxonomy Database (GTDB) to classify the genome.

How much diversity would we miss by confining our attention to the MAGs? [Prasoodanan, Maistrenko et al. (2025, preprint)](#ref-prasoodanan-2025) examined 92,187 metagenomes from a [subset of SPIRE](https://github.com/grp-schmidt/ms-census). They used marker genes to distinguish groups of organisms at species level. They would have missed most of these groups had they ignored the assembled stretches of sequence, or contigs, that could not be assigned to reconstructed genomes.
### Contextual data
[Kuhn et al. (2026)](#ref-kuhn-2026) describe how the Metalog curators harmonised the original sample descriptions across studies. Consider two surveys of seawater at the same site and salinity. Different filters may have retained organisms of different sizes. By recording filter size in comparable terms in Metalog, the curators preserve a distinction that we would miss if we compared sites on location and salinity alone.

The SPIRE maintainers [report](https://github.com/grp-bork/spire_contribute/issues/18#issuecomment-3957720942) that the Metalog curators included samples from SPIRE and from additional studies. The dates of the two releases matter. The maintainers [documented a study](https://github.com/grp-bork/spire_contribute/issues/23#issuecomment-6821641241) for which a link to SPIRE was already available before the corresponding records had been released there.

Readers can download the compressed Metalog tables by collection. In a separate table we can match local names for samples to the identifiers, or accessions, assigned by the archive. From these links we may recognise [several runs of one specimen](https://github.com/AthomsG/metalog_sandpiper_merge/tree/93475ddca23ec88b106d76b266c560180c391235). Under the [reported terms](https://github.com/microbiome/data/issues/22), the [Open Database Licence](https://opendatacommons.org/licenses/odbl/1-0/) applies to the database and the [Database Contents Licence](https://opendatacommons.org/licenses/dbcl/1-0/) to individual contents.

[Fullam et al. (2026, preprint)](#ref-fullam-2026b) describe *microntology*, a vocabulary for classifying habitats. In the [public mapping tables](https://github.com/grp-schmidt/microntology) the authors relate habitat tags to fields in Metalog and the European Nucleotide Archive (ENA). A sample may have several tags. The authors deposited the [vocabulary](https://doi.org/10.5281/zenodo.18162129) and the [annotations of public metagenomes](https://doi.org/10.5281/zenodo.18164252) separately. The terms for redistributing the sample annotations remain unclear.
## Genome collections
Several groups may have reconstructed genomes from the same population. Some authors distribute every genome that meets their quality criteria. Others also select one genome to represent each group of similar genomes. We need to know which set we are counting when we compare collections.
### Collections spanning many environments
What did the investigators mean when they assigned a sample to a particular habitat? Two teams may have used the same broad category for quite different environments. For comparisons across collections it helps to retain the original description of each site.
#### Microbiome Datahub
In [Microbiome Datahub](https://mdatahub.org/), described by [Mori et al. (2026)](#ref-mori-2026), the curators link predicted proteins to public assemblies. They use the Metagenome / Microbes Environmental Ontology, a controlled vocabulary, to describe the habitats in which the samples were taken.

For version 1, the [authors](https://github.com/microbiomedatahub/microbiome-datahub/blob/40629699d6585b89affcaafcf75c8bfa4167d6b5/docs/about.md) report 218,653 MAGs, which they annotated afresh using DFAST. Researchers working from another catalogue may therefore encounter a different set of gene predictions for the same assembly accession.

The authors make the data available without registration under the Creative Commons Attribution licence (CC BY 4.0). Their public [Zenodo deposit](https://zenodo.org/records/18073262) includes the sample descriptions and predictions of phenotypes, the traits an organism may exhibit. If we compare these predictions with traits observed in culture collections, we need to keep a record of which traits were inferred and which were measured.

According to the [bulk inventory](https://github.com/inspirewind/awesome-mag/blob/de1ab0cbaa0ad7e9a260be6aeacb70cf5479dac5/sources/mdatahub/metadata.yaml), the archive of 454,799,231 predicted proteins occupies 79 GB. A separate 7 GB table relates protein identifiers to assembly accessions. If we know the identifiers of the members of a family, we can count the contributing genomes from this table without downloading the sequences.

The authors also distribute representatives of clusters formed at 90% and 40% sequence identity. To count the copies within a cluster we would still need to know its membership. These sizes refer to the published file descriptions. They give no indication of how complete the links are for a particular family.
#### Rare Biosphere Genomes
[Aroney et al. (2025)](#ref-aroney-2025) reconstructed genomes by assembling the reads from several metagenomes together. In the [Rare Biosphere Genomes deposit](https://doi.org/10.5281/zenodo.15220963) they report 77,562 genomes from 800 such co-assemblies. A gene in a co-assembly may have come from just one of the contributing samples. If we attributed it to every sampling site in the group, we would overstate its geographical range.

According to the [inventory](https://github.com/inspirewind/awesome-mag/tree/de1ab0cbaa0ad7e9a260be6aeacb70cf5479dac5/sources/bin-chicken-rbgs), the files are publicly available under CC BY 4.0. The metadata occupy about 962 MB. The authors deposited the [aquatic genomes](https://doi.org/10.5281/zenodo.14890002) and the [genomes from other environments](https://doi.org/10.5281/zenodo.14915155) in separate Zenodo records, each of about 34 GB.
#### MGnify
[Richardson et al. (2023)](#ref-richardson-2023) describe [MGnify](https://www.ebi.ac.uk/metagenomics/), formerly EBI Metagenomics. Some investigators studied amplicons, the products of amplifying particular regions of DNA. Others studied shotgun metagenomes, in which fragments from across the genomes in a sample were sequenced together. The collection also includes RNA data. Several teams may have analysed the same sequencing run, so we need to distinguish the number of analyses from the number of runs.

For the [genome catalogues](https://ftp.ebi.ac.uk/pub/databases/metagenomics/mgnify_genomes/) described by [Gurbich et al. (2023)](#ref-gurbich-2023), the authors grouped isolate genomes and MAGs by biome, a broad category of environment. In their [public archive](https://github.com/inspirewind/awesome-mag/tree/de1ab0cbaa0ad7e9a260be6aeacb70cf5479dac5/sources/mgnify) readers can obtain assemblies, annotations and some pangenomes, which describe variation across groups of genomes. The [EMBL-EBI terms](https://www.ebi.ac.uk/about/terms-of-use/) and any applicable conditions set by the contributors govern reuse.

In the [genome manual](https://github.com/EBI-Metagenomics/EMG-docs/blob/fd552fc864dca1241233e0df740c63b40896df88/docs/genome-viewer.rst) the authors describe how they filter strains at 99.9% similarity and give preference to isolates when choosing a representative of a species. Two strains treated as redundant under that criterion may still differ in the presence of a gene family of interest.

The authors also group predicted proteins at four levels of sequence identity. Even at 50% identity, membership may differ from that of the UniRef50 protein clusters. The investigators started with different sets of proteins and used different criteria for grouping them.
#### gcMeta
[Sun et al. (2026)](#ref-sun-2026) describe gcMeta 2025. They report about 2.76 million MAGs in 50 catalogues organised by biome. Among the [public downloads](https://gcmeta.wdcm.org/download) we can choose between all MAGs and the species representatives. The compilers of the [inventory](https://github.com/inspirewind/awesome-mag/tree/de1ab0cbaa0ad7e9a260be6aeacb70cf5479dac5/sources/gcmeta) confirm free academic access. Whether users may redistribute the data remains unclear.
### Sampling across habitats
In Genomes from Earth’s Microbiomes we can compare genomes across a wide range of environments. Within a particular ecosystem we may want to examine variation on a much finer scale. In a river survey, for example, it matters where along a catchment the investigators took their samples.
#### Genomes from Earth's Microbiomes
[Nayfach et al. (2021)](#ref-nayfach-2021) reported 52,515 bacterial and archaeal MAGs in the Joint Genome Institute’s [GEM collection](https://portal.nersc.gov/GEM/) (Genomes from Earth’s Microbiomes). According to the [public inventory](https://github.com/inspirewind/awesome-mag/tree/de1ab0cbaa0ad7e9a260be6aeacb70cf5479dac5/sources/gem), a 12.4 MB table contains information on habitat and genome quality. The genomes and predicted proteins occupy about 40 GB and 27 GB respectively.

In the [release notes](https://portal.nersc.gov/GEM/README.md) the authors describe the MAGs as free to use. Whether readers may redistribute them remains unclear. Separate conditions apply to the source metagenomes.
#### Ocean Microbiomics Database
The Sunagawa group publishes the [Ocean Microbiomics Database](https://omdb.microbiomics.io/about) (OMDB). [Paoli et al. (2022)](#ref-paoli-2022) describe an earlier catalogue from the group. According to the [inventory of version 2.0](https://github.com/inspirewind/awesome-mag/tree/de1ab0cbaa0ad7e9a260be6aeacb70cf5479dac5/sources/omdb), the researchers reconstructed 274,282 genomes and assigned them to 32,022 groups at species level. These genomes came from 12,260 samples with geographical coordinates, collected across 348 projects.

The authors provide [public downloads](https://omdb.microbiomics.io/repository/ocean/suppl_info) without registration under CC BY 4.0. The compressed table relating genomes to samples occupies about 8 MB, compared with about 1.5 TB for the genome archive. Each row identifies a genome, the sample and study from which it came, and where to find the assembly, annotations and predicted genes. Counting each row as a visit to a sampling station would give disproportionate weight to samples from which the researchers recovered many genomes.
#### Soil microbiomes
For the Global Soil MAGs Project (SMAG), [Ma et al. (2023)](#ref-ma-2023) reconstructed 40,039 MAGs from 3,304 soil metagenomes across nine ecosystems. They assigned the genomes to 21,077 groups, or bins, at species level.

The [project maintainers](https://github.com/Caiyulu-818/SMAG) direct users to the [multipart archive on Zenodo](https://doi.org/10.5281/zenodo.8223844), available without registration under CC BY 4.0. During an [independent inspection](https://github.com/inspirewind/awesome-mag/blob/de1ab0cbaa0ad7e9a260be6aeacb70cf5479dac5/sources/smag/metadata.yaml) the reviewers counted 40,350 files in FASTA sequence format. We do not know why the number of files differs from the published number of genomes, or how many of the genomes also appear in the soil catalogues in MGnify and gcMeta.
#### Rivers and their catchments
For the Genome Resolved Open Watersheds database (GROWdb), [Borton et al. (2025)](#ref-borton-2025) studied 163 samples from 106 river sites in North America. They recovered 3,825 MAGs and retained 2,093 after grouping genomes at 99% identity. In the [geospatial documentation](https://github.com/rossyndicate/GROWdb) the authors distinguish measurements made at a site from estimates for the entire area draining into the river, its catchment. Several sites may share a catchment.

The [GROWdb authors](https://github.com/jmikayla1991/Genome-Resolved-Open-Watersheds-database-GROWdb) provide [public downloads under CC BY 4.0](https://github.com/inspirewind/awesome-mag/tree/de1ab0cbaa0ad7e9a260be6aeacb70cf5479dac5/sources/growdb). In the [North American release](https://doi.org/10.5281/zenodo.8173287) they include annotations and tables of gene expression. For the [global comparison](https://doi.org/10.5281/zenodo.11193259) they provide an inventory and 5,986 representative freshwater MAGs. The two deposits have the same project digital object identifier (DOI) and may overlap.
### Taxonomic and functional inventories
From a species inventory we can establish where a lineage was detected. To ask which functions members of that lineage might share, we need to know which genes the researchers assigned to each genome.
#### mOTUs
With the mOTUs software, researchers group organisms on the basis of ten marker genes that usually occur in a single copy. In [mOTUs DB](https://motus-db.org/), [Dmitrijeva et al. (2025)](#ref-dmitrijeva-2025) also provide the genomes from which they derived these groups. According to the [version 4.0 inventory](https://github.com/inspirewind/awesome-mag/tree/de1ab0cbaa0ad7e9a260be6aeacb70cf5479dac5/sources/motus-db), about 3.75 million genomes are publicly available under CC BY 4.0 as a download of roughly 2.7 TB. In the [separate metadata table](https://sunagawalab.ethz.ch/share/MOTUS/motus-tool/v4.0.0a/downloads.html) we can identify the study and environment of origin of a genome and whether the authors chose it as a representative.

For [version 4.1](https://github.com/motu-tool/mOTUs/tree/3231d97c883d38a9e18de48d96ed2f7e022f208f) the developers added about 150,000 MAGs while retaining the same 124,295 groups at species level. If we compared releases only by the number of taxa, we would overlook this increase in sampling within groups.
#### DeepOmics
In [MicrobialScope](https://microbial.deepomics.org/) we can compare genomes from isolates with MAGs. [Feng et al. (2026)](#ref-feng-2026) retained existing annotations and predicted genes for [previously unannotated genomes](https://github.com/deepomicslab/MicrobialScope-WEB/blob/63694d4178f9647a3bb16d3c0c6ec2d16daf3e46/public/docs/Database_introduction.md). A difference in gene counts between sources could therefore reflect how the researchers identified genes.

In the [download manual](https://github.com/deepomicslab/MicrobialScope-WEB/blob/63694d4178f9647a3bb16d3c0c6ec2d16daf3e46/public/docs/Database_download.md) the authors describe how to obtain metadata in bulk and export selected genomes. They give a different genome total in the introduction. They also refer to a plasmid identifier in the protein table. From these descriptions it is unclear how to relate individual proteins to the genomes from which they came.

Two further resources in DeepOmics concern plasmids and bacteriophages. In PlasmidScope ([2025](#ref-plasmidscope-2025)) the authors provide [files grouped by source](https://github.com/deepomicslab/plasmid_web/blob/62ed66e552e7c90388969d8d99c96210c5c27140/docs/Database_download.md). In PhageScope ([Wang et al., 2024a](#ref-wang-2024)) they distribute [bacteriophage genomes and annotations](https://github.com/deepomicslab/PhageScope). For all three resources the requirements for an account and the terms for redistribution remain uncertain. Bulk access to PhageScope also remains unverified.
## Gene catalogues and community profiles
We may recognise a gene family on a short fragment even when we cannot assign the fragment to a genome. We can therefore include the family in a gene catalogue. To describe the organisms detected in the same sample we would use a community profile. In some studies the authors inferred the composition of the community from a single marker gene.
### Global catalogues
How short can a gene be and still be recognised in an annotation? The minimum length that investigators accept affects the diversity they can observe. In a survey devoted to short proteins they may recover genes overlooked in a much larger collection.
#### Global Microbial Gene Catalogue
For the [Global Microbial Gene Catalogue](https://www.big-data-biology.org/project/gmgc/) (GMGC), [Coelho et al. (2022)](#ref-coelho-2022) studied 13,174 public metagenomes from 14 habitats. In their [project description](https://github.com/BigDataBiology/big-data-biology_org/blob/d2f5596f5e4ffb6b587800274bf69da8a657f960/projects/gmgc.md) they report over two billion predicted open reading frames, stretches of DNA that could encode proteins. They grouped these sequences into 303 million *unigenes* at 95% nucleotide identity. When they compared the predicted proteins, they distinguished about 32 million families. From the same contigs they also recovered 46,655 high-quality MAGs.

Several copies of a gene in one genome may belong to the same unigene. A gene on a contig that the researchers could not assign to a genome may appear only in the gene catalogue. The authors report that 0.6% of families accounted for half the unigenes. Two selections of the same number of families could therefore differ greatly in the number of sequences they contain.

Readers can obtain reference sequences and functional annotations from the [GMGC archive](https://gmgc.embl.de/) via the [documented public downloads](https://github.com/ngless-toolkit/ngless-contrib/blob/f6d4f7e029d098cd47baac56fe58caee93eb0ff0/gmgc.ngm/1.0/module.yaml). The authors retained the identifiers of the full catalogue in the [habitat subsets](https://github.com/ngless-toolkit/ngless-contrib/blob/f6d4f7e029d098cd47baac56fe58caee93eb0ff0/gmgc.ngm/README.md), so we can follow the same entries across wastewater, freshwater and built environments. In a separate subset they excluded the least prevalent half of the genes. A study of rare variation would lose some of the observations of greatest interest by using that subset.

The [authors' MIT licence](https://github.com/luispedro/Coelho2021_GMGCv1) applies to their software. Whether readers may redistribute the data and whether every file remains available are separate, unresolved questions.
#### Small proteins
Even in a complete assembly, investigators may miss small open reading frames when annotating genes. For the [Global Microbial smORFs Catalogue](https://gmsc.big-data-biology.org/) (GMSC), [Duan et al. (2024)](#ref-duan-2024) examined 63,410 metagenomes from 75 habitats and 87,920 isolate genomes. In their [description of the source material](https://github.com/BigDataBiology/Duan2024__GMSCv1_Construction_And_Analysis) they identify SPIRE and proGenomes as contributors.

The authors provide [public downloads](https://github.com/BigDataBiology/GMSC_website/blob/d213a38854bcec682bbd054429a4a55c3526417c/src/Download.elm) of sequences, cluster assignments and annotations, including [sample metadata and quality assessments](https://doi.org/10.5281/zenodo.11206513). They distinguished about 965 million predictions at 100% amino acid identity and about 288 million families at 90%. In some tables they used the position of a row to identify an entry. The metadata include study accessions, dates and geographical information. Rights to redistribute the complete collection remain unclear.
### Genes from particular environments
Even within one environment, the comparisons we can make depend on where the investigators took samples and how many samples they took at each site.
#### Ocean genes
[Sunagawa et al. (2015)](#ref-sunagawa-2015) described the Ocean Microbial Reference Gene Catalogue (OM-RGC), based on Tara Oceans and earlier marine surveys. In the first catalogue they reported over 40 million non-redundant genes. [Salazar et al. (2019)](#ref-salazar-2019) subsequently reported 47 million genes, 370 metagenomes and 187 metatranscriptomes from 126 stations. A metatranscriptome comprises the RNA transcripts recovered from a community. By comparing the RNA observations with the DNA records we can distinguish changes in gene expression from changes in the composition of the community.

In the [NGLess documentation](https://github.com/ngless-toolkit/ngless/blob/1a935c32ed3950bbd31ab7d6860324d81c7723f4/docs/sources/tutorial-ocean-metagenomics.rst) the authors describe how the full first catalogue was distributed. Access without registration and the terms for redistribution remain uncertain. The Tara surveys overlap. When comparing them with OMDB and GMGC we may encounter several identifiers for material collected from the same water sample and separated into different size fractions.
#### Topsoil
[Bahram et al. (2018)](#ref-bahram-2018) studied 7,560 subsamples of topsoil from 189 sites. They found that variation in gene composition was more strongly associated with environmental conditions than with geographical distance. We do not know how many of these samples also occur in SMAG. For a complete catalogue of the topsoil genes, both anonymous bulk access and permission to redistribute the data remain unconfirmed.
#### Aquatic habitats of the Tibetan Plateau
For the [Tibetan Plateau Microbial Catalog](https://ngdc.cncb.ac.cn/tpmc) (TPMC), researchers studied 498 metagenomes from aquatic habitats, including lakes, rivers and wetlands. The authors of the [2024 study](#ref-tibetanplateaumicr-2024) reported 296 million non-redundant genes and 32,355 MAGs. In the related catalogue known as TLGC the authors included the same samples and a further 109 from elsewhere in China.

According to the [inventory](https://github.com/inspirewind/awesome-mag/blob/de1ab0cbaa0ad7e9a260be6aeacb70cf5479dac5/sources/tpmc/metadata.yaml), the [public downloads](https://download.cncb.ac.cn/bigd/TPMC/TPMC_gene_catalog/) include tables relating gene clusters to MAGs (7.5 GB) and separate UniRef50 annotations (21.3 GB). If we use these annotations in a catalogue, we need to establish whether the authors assigned each gene to a UniRef50 cluster or classified only a representative. The authors describe their catalogues as free to use. Rights to redistribute them remain unclear. Separate conditions apply to the source metagenomes.
#### Wastewater treatment
[Wang et al. (2024b)](#ref-wang-2024b) studied microbial communities associated with anaerobic ammonium oxidation in 110 laboratory and full-scale treatment systems. From 193 metagenomes they reconstructed 7,474 genomes. They selected 1,768 representatives at strain level and 1,376 at species level. They also examined 43 public metagenomes. Even a gene family found in many species could be confined to just a few treatment systems.

The authors deposited the [gene catalogue and strain representatives](https://doi.org/10.6084/m9.figshare.25476583) on Figshare. The compilers of the [independent inventory](https://github.com/inspirewind/awesome-mag/blob/de1ab0cbaa0ad7e9a260be6aeacb70cf5479dac5/sources/anammox-microbiota/metadata.yaml) report a public download of 8.12 GB under CC BY 4.0. They encountered difficulties with automated transfers.
### Intestinal genes and community profiles
How closely does the abundance of a gene in the gut follow that of a species known to carry it? Several other species may carry the same gene. A change in its abundance need not coincide with a change in the abundance of any one species. To examine this relationship we would need both a catalogue of intestinal genes and a taxonomic profile of the same samples.
#### Human intestinal genes
[Li et al. (2014)](#ref-li-2014) combined observations from several cohorts in the Integrated Gene Catalogue (IGC), with about 9.9 million non-redundant human gut genes. In the [NGLess reference description](https://github.com/ngless-toolkit/ngless/blob/1a935c32ed3950bbd31ab7d6860324d81c7723f4/Modules/igc.ngm/1.0/module.yaml) the authors list the sequences and a table relating genes to functions. It is unclear whether readers can obtain the data in bulk without an account or redistribute them. Some of the same studies may also have contributed to GMGC and the collections of gut genomes.
#### Sandpiper and MicrobeAtlas
[Woodcroft et al. (2025)](#ref-woodcroft-2025) describe [Sandpiper](https://sandpiper.qut.edu.au/), a collection of taxonomic profiles from shotgun metagenomes. The public downloads are [described by users](https://github.com/AthomsG/metalog_sandpiper_merge/tree/93475ddca23ec88b106d76b266c560180c391235) as tables of runs and taxa. With a profile for each sample, we could ask how closely the geographical distribution of a gene family follows that of the organisms that might carry it.

For [MicrobeAtlas](https://microbeatlas.org/), [Rodrigues, Tackmann et al. (2025, preprint)](#ref-rodrigues-2025) characterised microbial communities from sequences of small-subunit ribosomal RNA. The [public downloads](https://microbeatlas.org/downloads/) include tables of abundance by sample for operational taxonomic units, groups of organisms distinguished here by their marker sequences. The authors of a [reanalysis](https://github.com/sunyucourse/microbiome-LDG/tree/84af3d92cc128b32c78d65d592a08d7404882f53) document the use of these tables. From the sample records we can also examine how unevenly investigators sampled different habitats. The terms for redistributing the Sandpiper and MicrobeAtlas profiles remain unconfirmed.

What observations did the investigators use to estimate each proportion in an abundance table? With Kraken 2 they can classify individual reads by short sequence matches ([Wood et al., 2019](#ref-wood-2019)). Where the sequence is shared by several species, they may be able to assign the read only to a higher taxonomic rank. In the original MetaPhlAn approach, [Segata et al. (2012)](#ref-segata-2012) estimated relative abundance from marker sequences characteristic of particular groups of related organisms, or clades.

Suppose two species share much of their sequence. We may be able to assign many reads to their common genus but very few to either species. The estimate based on distinctive markers can then differ from the proportion of all reads assigned directly to each species. To explain the discrepancy we need to know which parts of each genome distinguish the species and how the authors treated the reads they could not assign.
### An unresolved marine record
For the [Australian Ocean Data Network record](https://portal.aodn.org.au/search?uuid=5956fd44-f864-4811-9ec3-15499f1863c4) the title, associated publication, type of measurement and terms of use remain uncertain. The organisers of the [Australian Microbiome Initiative](https://github.com/AusMicrobiome/admin) describe their relationship with the earlier Marine Microbes project. Without knowing where the linked record came from or what was measured, we cannot compare it with the observations in a marine gene catalogue such as the Ocean Microbiomics Database (OMDB).
## Applications to this catalogue and phylogenomics
In the [OMDB 2.0 inventory](https://github.com/inspirewind/awesome-mag/blob/de1ab0cbaa0ad7e9a260be6aeacb70cf5479dac5/sources/omdb/metadata.yaml), the authors list separate counts for nucleotide sequences and their translations. Several nucleotide sequences can encode the same protein, so we may distinguish more sequences when comparing DNA than when comparing proteins. With GROWdb and OMDB we could ask how widely a family occurs among river and marine samples. Alternatively, we could ask how widely it occurs among the genomes reconstructed from those samples. A station where investigators recovered many genomes would carry more weight in the second comparison. Even when genomes agree across all the families we select, we still need to know which samples they came from.

[Kramer et al. (2026, preprint, Fig. 4)](#ref-kramer-2026) used Panmap to estimate the proportions of SARS-CoV-2 lineages in 22 wastewater samples from Point Loma, San Diego. To approximate the composition of each mixture, they used the lineage frequencies in clinical samples collected a week later. In a bacterial survey, we can likewise associate a gene detected in a mixed sample with a site and date. To assign the gene to a particular lineage in the sample we would need evidence linking it to a genome.

With [guenomu](https://github.com/leomrtns/guenomu) we can estimate a distribution of species trees from the trees of individual gene families, allowing for several copies per species. For an OMDB family we would need a credible assignment of each copy to a species through the genome in which it occurred. For a GMGC gene whose only known source is a marine sample, we could still use the site of collection to describe the family’s range.

We could use [genefam-dist](https://github.com/leomrtns/genefam-dist) to measure distances from each gene tree to the same set of reference species trees. Using the sample descriptions in Metalog, we could divide the families in SPIRE into those observed in just one habitat and those observed in several. If only one lineage occurs in a particular habitat, its families have fewer opportunities to distinguish among the reference trees. We would report which taxa were shared in each comparison alongside the distances.

To compare the communities themselves we could use UniFrac ([Lozupone and Knight, 2005](#ref-lozupone-2005)). For samples recorded in both Sandpiper and Metalog, we would first need to match the taxa to tips on a common evolutionary tree. For the original unweighted version of UniFrac, we sum the lengths of branches represented in just one community and divide by the total length of branches represented in either or both. Differences in community composition could help explain why a family is common in one habitat and rare in another.
## References
<a id="ref-aroney-2025"></a>Aroney et al. (2025). [Genomes of rare organisms inferred from groups of metagenomes]. *Nature Methods*. [doi:10.1038/s41592-025-02901-1](https://doi.org/10.1038/s41592-025-02901-1)

<a id="ref-bahram-2018"></a>Bahram et al. (2018). Structure and function of the global topsoil microbiome. *Nature 560, 233–237*. [doi:10.1038/s41586-018-0386-6](https://doi.org/10.1038/s41586-018-0386-6) · [Study notes](https://github.com/BigDataBiology/big-data-biology_org/blob/d2f5596f5e4ffb6b587800274bf69da8a657f960/papers/2018_topsoil.md)

<a id="ref-borton-2025"></a>Borton et al. (2025). [Genome Resolved Open Watersheds database (GROWdb)]. *Nature*. [doi:10.1038/s41586-024-08240-z](https://doi.org/10.1038/s41586-024-08240-z)

<a id="ref-coelho-2022"></a>Coelho et al. (2022). Towards the biogeography of prokaryotic genes. *Nature 601, 252–256*. [doi:10.1038/s41586-021-04233-4](https://doi.org/10.1038/s41586-021-04233-4) · [Study notes](https://github.com/BigDataBiology/big-data-biology_org/blob/d2f5596f5e4ffb6b587800274bf69da8a657f960/papers/2021_gmgc.md)

<a id="ref-dmitrijeva-2025"></a>Dmitrijeva et al. (2025). [mOTUs database and marker-based taxonomic profiles]. *Nucleic Acids Research*. [doi:10.1093/nar/gkae1004](https://doi.org/10.1093/nar/gkae1004)

<a id="ref-duan-2024"></a>Duan et al. (2024). [Global Microbial small open reading frames Catalogue]. *Nature Communications*. [doi:10.1038/s41467-024-51894-6](https://doi.org/10.1038/s41467-024-51894-6) · [Study notes](https://github.com/BigDataBiology/big-data-biology_org/blob/d2f5596f5e4ffb6b587800274bf69da8a657f960/papers/2024_GMSC.md)

<a id="ref-feng-2026"></a>Feng et al. (2026). [MicrobialScope collection of isolates and metagenome-assembled genomes]. *Nucleic Acids Research*. [doi:10.1093/nar/gkaf1234](https://doi.org/10.1093/nar/gkaf1234)

<a id="ref-fullam-2026b"></a>Fullam et al. (2026). [microntology and the annotation of microbial habitats]. *bioRxiv, preprint*. [doi:10.64898/2026.01.12.698811](https://doi.org/10.64898/2026.01.12.698811)

<a id="ref-gurbich-2023"></a>Gurbich et al. (2023). [MGnify genome catalogues by biome]. *Journal of Molecular Biology 435, 168016*. [doi:10.1016/j.jmb.2023.168016](https://doi.org/10.1016/j.jmb.2023.168016)

<a id="ref-kramer-2026"></a>Kramer et al. (2026). [Panmap and placement in a pangenome mutation-annotated network]. *bioRxiv, preprint, version 2*. [Source](https://www.biorxiv.org/content/10.64898/2026.03.29.711974v2)

<a id="ref-kuhn-2026"></a>Kuhn et al. (2026). [Metalog harmonisation of sample metadata]. *Nucleic Acids Research*. [doi:10.1093/nar/gkaf1118](https://doi.org/10.1093/nar/gkaf1118)

<a id="ref-li-2014"></a>Li et al. (2014). An integrated catalog of reference genes in the human gut microbiome. *Nature Biotechnology 32, 834–841*. [doi:10.1038/nbt.2942](https://doi.org/10.1038/nbt.2942)

<a id="ref-lozupone-2005"></a>Lozupone and Knight (2005). UniFrac: a new phylogenetic method for comparing microbial communities. *Applied and Environmental Microbiology 71, 8228–8235*. [doi:10.1128/AEM.71.12.8228-8235.2005](https://doi.org/10.1128/AEM.71.12.8228-8235.2005)

<a id="ref-ma-2023"></a>Ma et al. (2023). [Global Soil MAGs Project]. *Nature Communications*. [doi:10.1038/s41467-023-43000-z](https://doi.org/10.1038/s41467-023-43000-z)

<a id="ref-mori-2026"></a>Mori et al. (2026). [Microbiome Datahub]. *Microbiome*. [doi:10.1186/s40168-026-02385-x](https://doi.org/10.1186/s40168-026-02385-x)

<a id="ref-nayfach-2021"></a>Nayfach et al. (2021). A genomic catalog of Earth’s microbiomes. *Nature Biotechnology 39, 499–509*. [doi:10.1038/s41587-020-0718-6](https://doi.org/10.1038/s41587-020-0718-6)

<a id="ref-paoli-2022"></a>Paoli et al. (2022). Biosynthetic potential of the global ocean microbiome. *Nature 607, 111–118*. [doi:10.1038/s41586-022-04862-3](https://doi.org/10.1038/s41586-022-04862-3)

<a id="ref-plasmidscope-2025"></a>[PlasmidScope] (2025). *Nucleic Acids Research*. [doi:10.1093/nar/gkae930](https://doi.org/10.1093/nar/gkae930)

<a id="ref-prasoodanan-2025"></a>Prasoodanan, Maistrenko et al. (2025). [Species-level groups in a subset of SPIRE metagenomes]. *bioRxiv, preprint*. [doi:10.1101/2025.06.26.661807](https://doi.org/10.1101/2025.06.26.661807)

<a id="ref-richardson-2023"></a>Richardson et al. (2023). [MGnify, microbiome sequence data and analysis]. *Nucleic Acids Research*. [doi:10.1093/nar/gkac1080](https://doi.org/10.1093/nar/gkac1080)

<a id="ref-rodrigues-2025"></a>Rodrigues, Tackmann et al. (2025). [MicrobeAtlas and global coverage of ribosomal RNA surveys]. *bioRxiv, preprint*. [doi:10.1101/2025.07.18.665519](https://doi.org/10.1101/2025.07.18.665519)

<a id="ref-salazar-2019"></a>Salazar et al. (2019). Gene expression changes and community turnover differentially shape the global ocean metatranscriptome. *Cell 179, 1068–1083*. [doi:10.1016/j.cell.2019.10.014](https://doi.org/10.1016/j.cell.2019.10.014) · [Study notes](https://github.com/BigDataBiology/big-data-biology_org/blob/d2f5596f5e4ffb6b587800274bf69da8a657f960/papers/2019_ocean_metaT.md)

<a id="ref-schmidt-2024"></a>Schmidt et al. (2024). [SPIRE database of metagenomes and genomes]. *Nucleic Acids Research*. [doi:10.1093/nar/gkad943](https://doi.org/10.1093/nar/gkad943)

<a id="ref-segata-2012"></a>Segata et al. (2012). Metagenomic microbial community profiling using unique clade-specific marker genes. *Nature Methods 9, 811–814*. [doi:10.1038/nmeth.2066](https://doi.org/10.1038/nmeth.2066)

<a id="ref-sun-2026"></a>Sun et al. (2026). [gcMeta 2025]. *Nucleic Acids Research*. [doi:10.1093/nar/gkaf1115](https://doi.org/10.1093/nar/gkaf1115)

<a id="ref-sunagawa-2015"></a>Sunagawa et al. (2015). Structure and function of the global ocean microbiome. *Science 348, 1261359*. [doi:10.1126/science.1261359](https://doi.org/10.1126/science.1261359)

<a id="ref-tibetanplateaumicr-2024"></a>[Tibetan Plateau Microbial Catalog] (2024). *Nature Communications*. [doi:10.1038/s41467-024-45895-8](https://doi.org/10.1038/s41467-024-45895-8)

<a id="ref-wang-2024"></a>Wang et al. (2024a). PhageScope: a well-annotated bacteriophage database with automatic analyses and visualizations. *Nucleic Acids Research 52, D756–D761*. [doi:10.1093/nar/gkad979](https://doi.org/10.1093/nar/gkad979)

<a id="ref-wang-2024b"></a>Wang et al. (2024b). [Gene catalogue of communities in wastewater treatment systems]. *Water Research, 122356*. [doi:10.1016/j.watres.2024.122356](https://doi.org/10.1016/j.watres.2024.122356)

<a id="ref-wood-2019"></a>Wood, D. E., Lu, J. and Langmead, B. (2019). Improved metagenomic analysis with Kraken 2. *Genome Biology 20, 257*. [doi:10.1186/s13059-019-1891-0](https://doi.org/10.1186/s13059-019-1891-0)

<a id="ref-woodcroft-2025"></a>Woodcroft et al. (2025). [Sandpiper taxonomic profiles of shotgun metagenomes]. *Nature Biotechnology*. [doi:10.1038/s41587-025-02738-1](https://doi.org/10.1038/s41587-025-02738-1)
