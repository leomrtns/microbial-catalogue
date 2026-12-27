# Metagenomes and their environments
Two gene families in one marine sample may belong to different organisms. Their assignment to the same metagenome-assembled genome (MAG) depends on how the authors grouped the fragments. Fragments from different organisms can inflate the apparent copy number, whereas closely related paralogues may collapse into a single copy during assembly.

For each MAG we would retain the source samples and the authors’ estimates of completeness and contamination. Even where the host remains uncertain, a gene on an unassigned fragment can help describe the geographical range of a family.
## SPIRE and Metalog
[SPIRE](https://spire.embl.de/) links reconstructed genomes to samples. In [Metalog](https://metalog.embl.de/) we can compare investigators’ original descriptions of those samples with the corresponding harmonised fields.
### Genomes and samples
[Schmidt et al. (2024)](#ref-schmidt-2024) describe SPIRE. The [authors' overview](https://github.com/grp-bork/spire/tree/abd8205caa1003e8bfb6079635891da5250e70bb) records over 100,000 metagenomes from more than 700 studies. The [public downloads](https://spire.embl.de/downloads) include assemblies, MAGs and predicted genes in nucleotide and protein form, grouped by study. The [release inventory](https://github.com/inspirewind/awesome-mag/tree/de1ab0cbaa0ad7e9a260be6aeacb70cf5479dac5/sources/spire) cites the [project FAQ](https://spire.embl.de/faqs) for the CC BY-SA 4.0 licence. We found no separate release for `spire-dev`.

The [`derived_from_sample` field](https://github.com/grp-bork/spire_contribute/issues/4#issuecomment-1917129411) links each genome to its sample within a study. A genome can appear under different genera in two sources. The SPIRE maintainers [explained a discrepancy](https://github.com/grp-bork/spire_contribute/issues/22#issuecomment-4874974692) between the original table and the website by a change in the Genome Taxonomy Database (GTDB) release used for classification.

[Prasoodanan, Maistrenko et al. (2025, preprint)](#ref-prasoodanan-2025) examined 92,187 metagenomes from a [subset of SPIRE](https://github.com/grp-schmidt/ms-census). Most of the species-level groups they distinguished by marker genes would have escaped detection had they ignored contigs outside reconstructed genomes.
### Contextual data
[Kuhn et al. (2026)](#ref-kuhn-2026) describe how the Metalog curators harmonised the original sample descriptions across studies. In marine surveys, filter size affects which organisms enter a sample, even if the coordinates and salinity agree. Metalog can preserve this distinction across studies. The SPIRE maintainers [report](https://github.com/grp-bork/spire_contribute/issues/18#issuecomment-3957720942) that Metalog includes the SPIRE samples and additional studies. They [documented a study](https://github.com/grp-bork/spire_contribute/issues/23#issuecomment-6821641241) whose link to SPIRE preceded the corresponding release.

Metalog offers public downloads of compressed tables by collection. A separate mapping between sample aliases and archive accessions can reveal [several runs of one specimen](https://github.com/AthomsG/metalog_sandpiper_merge/tree/93475ddca23ec88b106d76b266c560180c391235). The [reported terms](https://github.com/microbiome/data/issues/22) distinguish the [Open Database Licence](https://opendatacommons.org/licenses/odbl/1-0/) for the database from the [Database Contents Licence](https://opendatacommons.org/licenses/dbcl/1-0/) for individual contents.

[Fullam et al. (2026, preprint)](#ref-fullam-2026b) describe *microntology*. Its [public mapping tables](https://github.com/grp-schmidt/microntology) relate habitat tags to Metalog and European Nucleotide Archive (ENA) fields. A sample can carry several tags. The [vocabulary](https://doi.org/10.5281/zenodo.18162129) and [annotations of public metagenomes](https://doi.org/10.5281/zenodo.18164252) have separate deposits. Terms for redistributing the sample annotations remain unconfirmed.
## Genome collections
A collection may include several reconstructions of the same population. Some authors distribute every genome that meets their quality criteria. Others also supply a representative of each group of similar genomes.
### Collections spanning many environments
For a comparison across habitats we need to recover the original description of each site. Even when two collections use the same broad category, their samples may come from different environments within it.
#### Microbiome Datahub
[Microbiome Datahub](https://mdatahub.org/) links predicted proteins to public assemblies and describes habitats using the Metagenome / Microbes Environmental Ontology. [Mori et al. (2026)](#ref-mori-2026) describe the resource. The [authors](https://github.com/microbiomedatahub/microbiome-datahub/blob/40629699d6585b89affcaafcf75c8bfa4167d6b5/docs/about.md) report 218,653 MAGs for version 1, reannotated with DFAST. An assembly present in another catalogue can therefore have a second set of gene predictions under the same accession.

The authors make the data available without registration under CC BY 4.0. The public [Zenodo deposit](https://zenodo.org/records/18073262) includes metadata and predicted phenotypes. The environmental terms describe the source of a sample. Predicted phenotypes need to retain their status as inferences if we compare them with observations from culture collections.

The [bulk inventory](https://github.com/inspirewind/awesome-mag/blob/de1ab0cbaa0ad7e9a260be6aeacb70cf5479dac5/sources/mdatahub/metadata.yaml) lists 454,799,231 predicted proteins in a 79 GB archive. A separate 7 GB table links protein identifiers to assembly accessions. For a family with known member identifiers, these links would let us count the contributing genomes while leaving the sequences on the server. The authors also distribute representatives of clusters at 90% and 40% identity. To count copies within a cluster, we would still need its membership. We verified the file descriptions only.
#### Rare Biosphere Genomes
[Aroney et al. (2025)](#ref-aroney-2025) reconstructed genomes from groups of metagenomes. The [Rare Biosphere Genomes deposit](https://doi.org/10.5281/zenodo.15220963) reports 77,562 genomes from 800 such coassemblies. A gene in a coassembly may originate in just one contributing sample. Assigning it to every site in the group would overstate its geographical range.

The [inventory](https://github.com/inspirewind/awesome-mag/tree/de1ab0cbaa0ad7e9a260be6aeacb70cf5479dac5/sources/bin-chicken-rbgs) reports public access under CC BY 4.0. The metadata occupy about 962 MB. Separate Zenodo records hold the [aquatic genomes](https://doi.org/10.5281/zenodo.14890002) and [genomes from other environments](https://doi.org/10.5281/zenodo.14915155), about 34 GB each.
#### MGnify
[Richardson et al. (2023)](#ref-richardson-2023) describe [MGnify](https://www.ebi.ac.uk/metagenomics/), formerly EBI Metagenomics. It covers amplicons, shotgun metagenomes and RNA data. Several analyses may refer to one sequencing run.

The [genome catalogues](https://ftp.ebi.ac.uk/pub/databases/metagenomics/mgnify_genomes/) described by [Gurbich et al. (2023)](#ref-gurbich-2023) contain isolates and MAGs organised by biome. Their [public archive](https://github.com/inspirewind/awesome-mag/tree/de1ab0cbaa0ad7e9a260be6aeacb70cf5479dac5/sources/mgnify) includes assemblies, annotations and some pangenomes under [EMBL-EBI terms](https://www.ebi.ac.uk/about/terms-of-use/) and any applicable conditions from contributors.

The [genome manual](https://github.com/EBI-Metagenomics/EMG-docs/blob/fd552fc864dca1241233e0df740c63b40896df88/docs/genome-viewer.rst) describes a strain filter at 99.9% similarity and a preference for isolates as species representatives. Two strains considered redundant could still differ at a family of interest. The authors group predicted proteins at four levels of identity. Even at 50%, membership may differ from UniRef50 because the source proteins and clustering criteria differ.
#### gcMeta
[Sun et al. (2026)](#ref-sun-2026) describe gcMeta 2025, with about 2.76 million MAGs in 50 biome catalogues. The [public downloads](https://gcmeta.wdcm.org/download) distinguish all MAGs from species representatives. The [inventory](https://github.com/inspirewind/awesome-mag/tree/de1ab0cbaa0ad7e9a260be6aeacb70cf5479dac5/sources/gcmeta) confirms free academic access. Redistribution rights remain unclear.
### Sampling across habitats
The broad survey in Genomes from Earth’s Microbiomes gives a point of comparison for collections devoted to particular ecosystems. In a river survey, for example, we can ask where along a catchment the samples were taken.
#### Genomes from Earth's Microbiomes
[Nayfach et al. (2021)](#ref-nayfach-2021) reported 52,515 bacterial and archaeal MAGs in the Joint Genome Institute’s [GEM collection](https://portal.nersc.gov/GEM/). The [public inventory](https://github.com/inspirewind/awesome-mag/tree/de1ab0cbaa0ad7e9a260be6aeacb70cf5479dac5/sources/gem) lists a 12.4 MB metadata table with habitat and quality fields. The genomes and predicted proteins occupy about 40 GB and 27 GB respectively. The [release notes](https://portal.nersc.gov/GEM/README.md) describe the MAGs as free to use. Redistribution rights remain unclear and separate conditions apply to the source metagenomes.
#### Ocean Microbiomics Database
The Sunagawa group publishes the [Ocean Microbiomics Database](https://omdb.microbiomics.io/about) (OMDB). [Paoli et al. (2022)](#ref-paoli-2022) describe an earlier catalogue from the group. The [inventory of version 2.0](https://github.com/inspirewind/awesome-mag/tree/de1ab0cbaa0ad7e9a260be6aeacb70cf5479dac5/sources/omdb) lists 274,282 reconstructed genomes in 32,022 species-level groups from 12,260 georeferenced samples across 348 projects.

OMDB offers [public downloads](https://omdb.microbiomics.io/repository/ocean/suppl_info) without registration under CC BY 4.0. The compressed table of links occupies about 8 MB and the genome archive about 1.5 TB. Each row associates a genome with a sample and study and points to the assembly, annotations and predicted genes. Counting rows as visits to a station would give disproportionate weight to samples that yielded many genomes.
#### Soil microbiomes
[Ma et al. (2023)](#ref-ma-2023) reconstructed 40,039 MAGs from 3,304 soil metagenomes across nine ecosystems for the Global Soil MAGs Project (SMAG). They grouped these genomes into 21,077 species-level bins.

The [project maintainers](https://github.com/Caiyulu-818/SMAG) direct users to the [multipart archive on Zenodo](https://doi.org/10.5281/zenodo.8223844), available without registration under CC BY 4.0. An [independent inspection](https://github.com/inspirewind/awesome-mag/blob/de1ab0cbaa0ad7e9a260be6aeacb70cf5479dac5/sources/smag/metadata.yaml) recorded 40,350 FASTA files. The discrepancy with the published genome count remains unexplained. Overlap with the soil catalogues in MGnify and gcMeta remains to be quantified.
#### Rivers and their catchments
For the Genome Resolved Open Watersheds database (GROWdb), [Borton et al. (2025)](#ref-borton-2025) studied 163 samples from 106 North American river sites. They recovered 3,825 MAGs and retained 2,093 at 99% identity. The [geospatial documentation](https://github.com/rossyndicate/GROWdb) distinguishes measurements at a site from estimates for the entire catchment. Several sites can share the same catchment.

The [GROWdb authors](https://github.com/jmikayla1991/Genome-Resolved-Open-Watersheds-database-GROWdb) provide [public downloads under CC BY 4.0](https://github.com/inspirewind/awesome-mag/tree/de1ab0cbaa0ad7e9a260be6aeacb70cf5479dac5/sources/growdb). The [North American release](https://doi.org/10.5281/zenodo.8173287) includes annotations and expression tables. The [global comparison](https://doi.org/10.5281/zenodo.11193259) contains an inventory and 5,986 representative freshwater MAGs. The two records share a project DOI and may overlap.
### Taxonomic and functional inventories
An inventory of species can tell us where a lineage was detected. To ask which functions its members might share we need to recover the genes assigned to individual genomes.
#### mOTUs
The mOTUs profiler groups organisms using ten single-copy marker genes. In [mOTUs DB](https://motus-db.org/), [Dmitrijeva et al. (2025)](#ref-dmitrijeva-2025) also provide the genomes behind those groups. The [version 4.0 inventory](https://github.com/inspirewind/awesome-mag/tree/de1ab0cbaa0ad7e9a260be6aeacb70cf5479dac5/sources/motus-db) lists about 3.75 million genomes as a public download of roughly 2.7 TB under CC BY 4.0. The [separate metadata table](https://sunagawalab.ethz.ch/share/MOTUS/motus-tool/v4.0.0a/downloads.html) includes representative status, study and environment.

In [version 4.1](https://github.com/motu-tool/mOTUs/tree/3231d97c883d38a9e18de48d96ed2f7e022f208f) the developers added about 150,000 MAGs while retaining the same 124,295 species-level units. The number of taxa alone would conceal this additional sampling.
#### DeepOmics
[MicrobialScope](https://microbial.deepomics.org/) combines isolates and MAGs. [Feng et al. (2026)](#ref-feng-2026) retained existing annotations and made predictions for [previously unannotated genomes](https://github.com/deepomicslab/MicrobialScope-WEB/blob/63694d4178f9647a3bb16d3c0c6ec2d16daf3e46/public/docs/Database_introduction.md). A difference in gene counts between sources could reflect how the genes were called.

The [download manual](https://github.com/deepomicslab/MicrobialScope-WEB/blob/63694d4178f9647a3bb16d3c0c6ec2d16daf3e46/public/docs/Database_download.md) describes bulk metadata and exports of selected genomes. It gives a different genome total from the introduction and refers to a plasmid identifier in the protein table. This leaves the link between proteins and genomes uncertain.

Other DeepOmics resources include PlasmidScope ([2025](#ref-plasmidscope-2025)), with [files grouped by source](https://github.com/deepomicslab/plasmid_web/blob/62ed66e552e7c90388969d8d99c96210c5c27140/docs/Database_download.md), and PhageScope ([Wang et al., 2024a](#ref-wang-2024)), with [bacteriophage genomes and annotations](https://github.com/deepomicslab/PhageScope). Account requirements and redistribution terms remain unverified for all three resources, as does bulk access to PhageScope.
## Gene catalogues and community profiles
A family found on a short fragment can contribute to a gene catalogue even when we cannot assign the fragment to a genome. A community profile summarises the organisms detected in the sample, sometimes on the evidence of a single marker.
### Global catalogues
The minimum length of an annotated gene affects the diversity we can observe. A survey devoted to short proteins may recover genes overlooked in a much larger collection.
#### Global Microbial Gene Catalogue
For the [Global Microbial Gene Catalogue](https://www.big-data-biology.org/project/gmgc/) (GMGC), [Coelho et al. (2022)](#ref-coelho-2022) studied 13,174 public metagenomes from 14 habitats. Their [project description](https://github.com/BigDataBiology/big-data-biology_org/blob/d2f5596f5e4ffb6b587800274bf69da8a657f960/projects/gmgc.md) reports over two billion predicted open reading frames. At 95% nucleotide identity they grouped these into 303 million *unigenes*. At the protein level they distinguished about 32 million families. They also recovered 46,655 high-quality MAGs from the same contigs.

Several copies in one genome could contribute to the same unigene. Conversely, genes from unassigned contigs may occur only in the gene catalogue. The authors report that 0.6% of families accounted for half the unigenes. Two selections of the same number of families could therefore differ greatly in the number of sequences they contain.

The [GMGC archive](https://gmgc.embl.de/) has [documented public downloads](https://github.com/ngless-toolkit/ngless-contrib/blob/f6d4f7e029d098cd47baac56fe58caee93eb0ff0/gmgc.ngm/1.0/module.yaml) for reference sequences and functional annotations. The [habitat subsets](https://github.com/ngless-toolkit/ngless-contrib/blob/f6d4f7e029d098cd47baac56fe58caee93eb0ff0/gmgc.ngm/README.md) preserve the identifiers of the full catalogue, which makes comparisons between wastewater, freshwater and built environments straightforward. A separate subset excludes the least prevalent half of the genes, including rare variation we want to retain. The [authors' MIT licence](https://github.com/luispedro/Coelho2021_GMGCv1) covers their software. Redistribution rights for the data and current availability of every file remain unclear.
#### Small proteins
Small open reading frames can escape annotation even in complete assemblies. For the [Global Microbial smORFs Catalogue](https://gmsc.big-data-biology.org/) (GMSC), [Duan et al. (2024)](#ref-duan-2024) examined 63,410 metagenomes from 75 habitats and 87,920 isolate genomes. Their [description of the source material](https://github.com/BigDataBiology/Duan2024__GMSCv1_Construction_And_Analysis) identifies SPIRE and proGenomes as contributors.

GMSC offers [public downloads](https://github.com/BigDataBiology/GMSC_website/blob/d213a38854bcec682bbd054429a4a55c3526417c/src/Download.elm) of sequences, cluster assignments and annotations, including [sample metadata and quality assessments](https://doi.org/10.5281/zenodo.11206513). At 100% amino acid identity the authors distinguish about 965 million predictions. At 90% they recognise about 288 million families. Some tables identify entries by row position. The metadata include study accessions, dates and geographical information. Rights to redistribute the complete collection remain unclear.
### Genes from particular environments
Within a single environment, the distribution of sampling sites and the number of samples taken at each site determine which comparisons we can make.
#### Ocean genes
[Sunagawa et al. (2015)](#ref-sunagawa-2015) described the Ocean Microbial Reference Gene Catalogue (OM-RGC) from Tara Oceans and earlier marine surveys. Their first catalogue contained over 40 million non-redundant genes. [Salazar et al. (2019)](#ref-salazar-2019) subsequently reported 47 million genes, 370 metagenomes and 187 metatranscriptomes from 126 stations. The RNA observations help distinguish variation in community composition from variation in gene expression.

The [NGLess documentation](https://github.com/ngless-toolkit/ngless/blob/1a935c32ed3950bbd31ab7d6860324d81c7723f4/docs/sources/tutorial-ocean-metagenomics.rst) describes distribution of the full first catalogue. Current access without registration and redistribution terms remain unverified. The Tara surveys overlap. In comparisons with OMDB and GMGC, the same water collection may have several identifiers for different size fractions.
#### Topsoil
[Bahram et al. (2018)](#ref-bahram-2018) studied topsoil at 189 sites with 7,560 subsamples. Gene composition varied more strongly with environmental conditions than with geographical distance. Overlap with SMAG, bulk access without registration and redistribution rights for a complete topsoil gene catalogue remain unresolved.
#### Aquatic habitats of the Tibetan Plateau
The [Tibetan Plateau Microbial Catalog](https://ngdc.cncb.ac.cn/tpmc) (TPMC) covers 498 aquatic metagenomes, including lakes, rivers and wetlands. The authors of the [2024 study](#ref-tibetanplateaumicr-2024) reported 296 million non-redundant genes and 32,355 MAGs. The related TLGC catalogue includes those same samples and a further 109 from elsewhere in China.

The [inventory](https://github.com/inspirewind/awesome-mag/blob/de1ab0cbaa0ad7e9a260be6aeacb70cf5479dac5/sources/tpmc/metadata.yaml) lists [public downloads](https://download.cncb.ac.cn/bigd/TPMC/TPMC_gene_catalog/) of gene cluster membership in MAGs (7.5 GB) and separate UniRef50 annotations (21.3 GB). For our catalogue it matters whether a UniRef50 assignment applies to an individual gene or to a cluster representative. The project describes the catalogues as free to use. Redistribution rights remain unclear and separate conditions govern the original metagenomes.
#### Wastewater treatment
[Wang et al. (2024b)](#ref-wang-2024b) studied communities associated with anaerobic ammonium oxidation in 110 laboratory and full-scale systems. From 193 metagenomes they reconstructed 7,474 genomes, with 1,768 representatives at strain level and 1,376 at species level. They also examined 43 public metagenomes. A gene family shared by many species could still be confined to a few treatment systems.

The authors deposited the [gene catalogue and strain representatives](https://doi.org/10.6084/m9.figshare.25476583) on Figshare. The [independent inventory](https://github.com/inspirewind/awesome-mag/blob/de1ab0cbaa0ad7e9a260be6aeacb70cf5479dac5/sources/anammox-microbiota/metadata.yaml) reports a public download of 8.12 GB under CC BY 4.0 and difficulties with automated transfers.
### Intestinal genes and community profiles
A catalogue of intestinal genes and a taxonomic profile of the same samples would answer different questions. Changes in the abundance of a gene need not follow changes in the abundance of any one species that carries it.
#### Human intestinal genes
[Li et al. (2014)](#ref-li-2014) combined several cohorts in the Integrated Gene Catalogue (IGC) of about 9.9 million non-redundant human gut genes. The [NGLess reference description](https://github.com/ngless-toolkit/ngless/blob/1a935c32ed3950bbd31ab7d6860324d81c7723f4/Modules/igc.ngm/1.0/module.yaml) lists the sequences and a functional mapping table. Current bulk access without an account and redistribution rights remain unconfirmed. Some studies may recur in GMGC and the gut genome collections.
#### Sandpiper and MicrobeAtlas
[Woodcroft et al. (2025)](#ref-woodcroft-2025) describe [Sandpiper](https://sandpiper.qut.edu.au/), a collection of taxonomic profiles from shotgun metagenomes. Public downloads are [described by users](https://github.com/AthomsG/metalog_sandpiper_merge/tree/93475ddca23ec88b106d76b266c560180c391235) as tables of runs and taxa. A profile could help explain whether the geographical distribution of a family reflects that of its potential hosts.

[MicrobeAtlas](https://microbeatlas.org/) covers small-subunit ribosomal RNA ([Rodrigues, Tackmann et al. (2025, preprint)](#ref-rodrigues-2025)). The [public downloads](https://microbeatlas.org/downloads/) include sample abundance tables for operational taxonomic units, as documented in a [reanalysis](https://github.com/sunyucourse/microbiome-LDG/tree/84af3d92cc128b32c78d65d592a08d7404882f53). These tables can reveal how unevenly habitats were sampled. Redistribution terms for both sets of profiles remain unconfirmed.

When interpreting an abundance table, it helps to identify the observations from which the authors estimated each proportion. Kraken 2 uses short sequence matches to classify individual reads ([Wood et al., 2019](#ref-wood-2019)). A read shared by several species may support only a higher taxonomic rank. In the original MetaPhlAn approach, [Segata et al. (2012)](#ref-segata-2012) estimated relative abundance from markers characteristic of particular clades.

Suppose two species share much of their sequence. A large number of reads may support their common genus while few distinguish the species. An estimate based on distinctive markers can then differ from the proportion of all reads assigned directly to each species. To interpret a discrepancy we need to know how much of each genome was informative and how the authors treated the reads that could not be resolved.
### An unresolved marine record
We could not identify the title, publication, measurement type or terms of the [Australian Ocean Data Network record](https://portal.aodn.org.au/search?uuid=5956fd44-f864-4811-9ec3-15499f1863c4). The [Australian Microbiome Initiative](https://github.com/AusMicrobiome/admin) documents its relationship with the earlier Marine Microbes project. The origin of the linked record remains uncertain.
## Applications to this catalogue and phylogenomics
The [ocean inventory](inventories.md#reading-an-environmental-catalogue) illustrates how translation alone changes the number of distinct entries. A comparison of GROWdb and OMDB could describe a family’s distribution across river and marine samples or across the genomes reconstructed from them. Recovering many genomes at one station affects these two estimates differently. Even when genomes agree across all the selected families, their original sample associations matter.

[Kramer et al. (2026, preprint, Fig. 4)](#ref-kramer-2026) used Panmap to estimate the proportions of SARS-CoV-2 lineages in 22 wastewater samples from Point Loma, San Diego. Lineage frequencies in clinical samples collected a week later served as a proxy for the composition of each mixture. In a bacterial survey, a gene detected in a mixed sample can likewise be associated with a site and a date. Assigning it to a particular lineage in that sample requires evidence linking the gene to a genome.

[guenomu](https://github.com/leomrtns/guenomu) estimates a distribution of species trees from collections of gene trees, allowing several copies per species. For an OMDB family, each copy needs a credible assignment to a species through its source genome. A GMGC gene known only from a marine sample still contributes to a description of the family’s range.

[genefam-dist](https://github.com/leomrtns/genefam-dist) can compare the distances of individual gene trees to the same set of reference species trees. Metalog’s sample descriptions distinguish SPIRE families recorded in one habitat from those recorded in several. If only one lineage occurs in a particular habitat, its families have fewer opportunities to distinguish among the reference trees. We would report the taxa shared by each comparison alongside the distances.

UniFrac ([Lozupone and Knight, 2005](#ref-lozupone-2005)) compares the communities themselves. For samples shared by Sandpiper and Metalog, the original unweighted measure describes the fraction of branch length unique to either community, provided the taxa correspond to tips on a common phylogeny. Differences in community composition could help explain why a family is common in one habitat and rare in another.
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
