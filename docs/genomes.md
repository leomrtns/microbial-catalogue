# Genome collections
How many independent observations of a gene do we have when two laboratories report it? Both laboratories may have reconstructed the genome from the same reads, the individual sequences deposited after a sequencing experiment. We call the reconstructed genome an *assembly*. Even if both laboratories recovered exactly the same DNA sequence, their annotations may differ. For example, the researchers may have placed the start of the gene at different positions.

To compare the annotations, we first need to identify the assembly each laboratory used. The researchers who compiled AllTheBacteria and BakRep annotated many of the same assemblies. Where the sequences are identical we can study differences in the annotation alone. To describe the geographical distribution of the gene we also need to establish which assemblies came from independently collected samples.

An archive, a collection of annotated assemblies and a set of reference genomes may all contain records for the same isolate. We can follow that isolate through the three collections by examining how the authors identified the original specimen, which assembly they annotated and why they chose a particular genome to represent its relatives. Each choice has consequences for the gene counts we compare across species.
## AllTheBacteria
[Hunt et al. (2024, preprint)](#ref-hunt-2024) assembled bacterial genomes from public Illumina sequencing reads obtained from individual isolates. In [AllTheBacteria](https://allthebacteria.org/) (ATB) they included samples for which the original investigators had deposited the reads without ever submitting an assembly.

The organisers publish additional batches of assemblies. Counting only the latest batch would leave out earlier isolates. Conversely, if we started from an export combining several batches and added the individual increments, we would count some assemblies twice. For example, an export covering release 0.2 and the August 2024 increment already includes the August additions.

The authors annotated the first two batches, release 0.2 and the August 2024 increment, with version 1.9.4 of the genome annotation program Bakta and version 5.1 of its full database. In their [status tables](https://github.com/AllTheBacteria/ATB_website/blob/fbafcd83708512df6c1d778021ec02a3d6c11bf7/src/content/docs/docs/annotation.md) they recorded whether annotation succeeded for each assembly. Where it failed we cannot tell from the annotation whether a given gene family was present.
### Storage and access
How much disk space can we save by storing similar assemblies together? In [release 0.2](https://github.com/AllTheBacteria/ATB_website/blob/fbafcd83708512df6c1d778021ec02a3d6c11bf7/src/content/docs/docs/assemblies.md), the sequences in FASTA format, a text format for storing named sequences, occupy about 3.1 terabytes (TB) when each file is compressed separately. The same genomes occupy 89 gigabytes (GB) when compressed in batches of up to approximately 4,000 files.

The organisers used the species assignments obtained with Sylph to help group similar assemblies with MiniPhy. They chose the order of the assemblies to improve compression. We can infer only a rough degree of relatedness from their proximity in a batch.

Once the genomes are grouped, their annotations take up far more space than the assemblies themselves. The ATB team reports over 35 TB of raw output from Bakta. After compression, the files of annotations in JSON, a format for structured text, occupy about 1.3 TB for release 0.2 and a further 0.3 TB for the 2024-08 increment.

In the [Amazon Web Services registry](https://github.com/awslabs/open-data-registry/blob/9e80aa3440d30163bb45dbfe3c39042e8eb22fdc/datasets/allthebacteria.yaml), the organisers list the public assemblies and metadata through August 2024 under the MIT licence. Readers can obtain individual assemblies or compressed batches without an Amazon Web Services (AWS) account. The [ATB authors](https://github.com/AllTheBacteria/ATB_website/blob/fbafcd83708512df6c1d778021ec02a3d6c11bf7/src/content/docs/docs/faq.md) welcome research and publication with citation.

The authors list the bulk archives of annotations on the Open Science Framework (OSF). Different terms may apply to separate contributions. Access to the individual OSF archives remains unconfirmed.
### Comparing MiniPhy and PanMAN
With PanMAN, researchers can represent a group of aligned genomes by recording how their sequences differ along the branches of a tree. A change shared by all the descendants of one ancestor can be recorded once, on the branch leading to that ancestor. For three collections of bacterial genomes from the RefSeq reference database, [Walia et al. (2026, pp. 447–448)](#ref-walia-2026) found that the MiniPhy-XZ files occupied 4.3 to 20 times as much space as the corresponding PanMAN files.

How well would these estimates apply to ATB? Two of the RefSeq collections each contained 1,000 genomes with a mean pairwise Mash distance of 0.023. Mash distance is a measure of dissimilarity between sequences. Despite the identical means, the authors needed 101.8 MB for the *Escherichia coli* PanMAN and 200.8 MB for the *Klebsiella pneumoniae* PanMAN (Fig. 3a of their paper).

To place sequencing reads in a PanMAN, the developers of Panmap built a separate index. [Kramer et al. (2026, preprint, Table 1)](#ref-kramer-2026) started with a 5.1 MB PanMAN for 400 *Mycobacterium tuberculosis* genomes. The compressed index occupied 240 MB and peak memory use during indexing was 17.7 GB. To retrieve a sequence by its archive identifier, or accession, we could dispense with the Panmap index. We would still need an alignment and a tree to build the PanMAN.

To compare MiniPhy with PanMAN on a USB hard drive, we would measure the space occupied by the same assemblies under each representation, including any indices needed to retrieve them. We would then time two requests for equal numbers of assemblies, one confined to a single ATB batch and the other spread across many batches.

In the second case, we may need to read large parts of several compressed files to recover the requested sequences. For a gene family found in many species, the time needed to retrieve all the copies may therefore depend more on how they are distributed across files than on how many there are.
### Interpreting the metadata
For the initial batch the ATB team retained the links between samples and sequencing runs but lacked the original [European Nucleotide Archive (ENA) snapshot](https://github.com/AllTheBacteria/ATB_website/blob/main/src/content/docs/docs/metadata_sqlite.md). A snapshot is a copy of the records as they stood on a particular date. In a later export some records may have been withdrawn and some attributes revised. Even within the August 2024 release, the authors treated questionable metadata differently in the [flat files and SQLite database](https://github.com/AllTheBacteria/ATB_website/blob/main/src/content/docs/docs/sample_metadata.md).

In the [ATB browser](https://github.com/AllTheBacteria/ATB_website/blob/fbafcd83708512df6c1d778021ec02a3d6c11bf7/src/content/docs/docs/data_browser.md) we can inspect selected fields from the May 2025 collection and export up to 10,000 rows at a time. The developers grouped some geographical labels. For example, they reported England and Scotland under the United Kingdom. They also removed placeholder suffixes from genus and species names in the Genome Taxonomy Database (GTDB). Counting the genus names as displayed may therefore combine genera that the GTDB curators classify separately.

Some differences from the August 2024 assignments concern the classification itself. The ATB team applied [stricter criteria](https://github.com/AllTheBacteria/ATB_website/blob/main/src/content/docs/docs/species_id.md) to the combined collection. As a result, some isolates previously assigned to a species lacked a species assignment in May 2025.
### Collections derived from ATB
Several groups have returned to the same ATB assemblies to study different questions. When their estimates agree, part of the agreement may be due to the observations they share.
#### Forde group metadata
For the [December 2026 Forde group release](https://github.com/FordeGenomics/Metadata_AllTheBacteria/tree/0776371a03c1765caaa49e430f58771c755a2732), the authors prepared two tables from the first two ATB batches. One includes every assembly. In the other they retained only the assemblies that passed the ATB quality criteria. For each genome they recorded its identifier, species, collection year, country and quality flag. They also included the multilocus sequence type, a designation based on the variants found at a specified set of loci.

The authors worked from the ENA snapshot of 1 August 2024 and recovered information for another 1,563 genomes from an earlier export. In their [curation notes](https://github.com/FordeGenomics/Metadata_AllTheBacteria/blob/0776371a03c1765caaa49e430f58771c755a2732/202408/atb_metadata.ipynb) they explain how they dealt with ambiguous dates and locations. For the curated export they kept the year and country. A researcher interested in the day of collection or a more precise locality would need the submitted values in the original ENA records, where available.

Anyone can obtain the complete table without registering. To ask what proportion of the assemblies have a recorded country and year, we would include all assemblies in this table in the denominator. Restricting the count to those that passed the quality criteria would answer a different question about a selected group of assemblies. The authors request citation of ATB. They do not specify terms for redistributing the curated tables.
#### WhatsGNU-ATB
The authors of the [WhatsGNU-ATB collection](https://github.com/AllTheBacteria/ATB_website/blob/fbafcd83708512df6c1d778021ec02a3d6c11bf7/src/content/docs/docs/whatsgnu_panallelome.md) kept two kinds of records. One database lists exact protein matches by genome. A separate table relates each hash, an identifier calculated from the sequence, to the corresponding amino acid sequence.

The authors describe bulk access on OSF without an account. They distribute their [software](https://github.com/microbialARC/WhatsGNU-ATB) under the GNU General Public License version 3 (GPLv3). The terms for redistributing the database remain unclear.

The WhatsGNU team obtained protein records for **2,438,285 genomes** from the first two ATB batches. In their [account of the exclusions](https://github.com/AllTheBacteria/AllTheBacteria/blob/d6fc56cc2c20a7e18268806d1ac5ec58dcafc9d1/reproducibility/All-samples/whatsgnu-panallelome/README.md), they explain why this total was 2,092 below the number of assemblies. Bakta results were unavailable for 2,089 genomes. For two more the JSON files were incomplete, and for one there was no entry in the status table. These figures refer to the material available to the WhatsGNU team at the time.

[Moustafa and Planet (2020)](#ref-moustafa-2020) introduced WhatsGNU to assess how unusual a protein sequence is. In the ATB implementation, the score for a protein allele is the number of genomes in which that exact amino acid sequence occurs. A second identical copy in one genome leaves the score unchanged. A single amino acid substitution gives a different allele even if both proteins belong to the same family.

Two genomes with identical sets of protein alleles may differ in copy number or in the DNA sequences that encode those proteins. To distinguish paralogues, copies related by a gene duplication, we would need to retain each occurrence and its position in the assembly.
#### The ATB tree
In their [2026 documentation of the ATB phylogeny](https://github.com/AllTheBacteria/ATB_website/blob/fbafcd83708512df6c1d778021ec02a3d6c11bf7/src/content/docs/docs/phylogeny.md), the authors describe a tree of **2,399,238 samples** from the August 2024 collection. They included samples outside the high-quality subset. The total number of samples is 41,139 below the number of assemblies. The authors give no explanation for the difference. When comparing reports we must distinguish the samples represented at the tips of the tree from the assemblies with protein records and from those with a recorded country and year.

The authors report that they used 21,593 groups in constructing the tree. They assigned GTDB labels to whole groups. Neighbouring tips may therefore carry the same label because the authors classified them together.

They list the tree and its taxonomic table on OSF and provide a [public view in Taxonium](https://www.taxonium.org/atb). [Sanderson (2022)](#ref-sanderson-2022) describes how to explore trees of this size interactively. In the public display we can see whether many samples fall within particular clades, groups of descendants of a common ancestor. Permission to redistribute the tree under a separate licence remains unclear.
#### Representation of surveillance studies
Suppose investigators concentrate their surveillance on a few species. A gene might be common in one of those species and rare in the others. If investigators sample that species more often, we may see an increase in the overall frequency of the gene. The frequency within each species could have stayed exactly the same. The number of isolates contributed by each study is therefore as important as the overall number of isolates. To relate individual ATB records to clinical observations, researchers need identifiers that tie each isolate to its clinical record. The CABBAGE consortium made such links for a study of antimicrobial susceptibility.
## Assembly archives and reference collections
Each archived assembly has an accession. When curators choose one assembly to represent a group, they also make a judgement about how well that genome represents the others. To interpret a comparison of reference genomes we need to know both the accessions and the grounds for selecting those genomes.
### BakRep and the original 661k
[Fenske et al. (2024)](#ref-fenske-2024) built [BakRep](https://bakrep.computational.bio/) around the 661,405 assemblies of [Blackwell et al. (2021)](#ref-blackwell-2021). From the same set, [ATB included 661,384](https://github.com/AllTheBacteria/ATB_website/blob/main/src/content/docs/docs/release_history.md) in release 0.2. If we added the published BakRep cohort to ATB as new isolates, we would count much of the same collection twice.

The [BakRep authors](https://github.com/ag-computational-bio/bakrep-web/blob/90548e53612b8443c4419fdef0643c6859ee725b/src/views/AboutView.vue) annotated the assemblies with Bakta 1.7.0 and database 5.0. For taxonomic classification they used the GTDB toolkit (GTDB-Tk) with release R207. They list a [complete tabular export](https://github.com/ag-computational-bio/bakrep-web/blob/90548e53612b8443c4419fdef0643c6859ee725b/src/views/DownloadView.vue) and [batch access](https://github.com/ag-computational-bio/bakrep-cli) to annotations and quality reports. The licence for the records and their availability without registration remain uncertain.
### Samples, runs and assemblies
The European Nucleotide Archive, the Sequence Read Archive (SRA) at the US National Center for Biotechnology Information (NCBI) and the DNA Data Bank of Japan exchange public records ([Leinonen et al., 2011](#ref-leinonen-2011)). The same accession can therefore occur in all three archives.

Researchers describe the submitted material in a BioSample record ([Barrett et al., 2012](#ref-barrett-2012)). They may have carried out several experiments on that material, each involving several sequencing runs. The ATB team sometimes used more than one run to reconstruct a single assembly.

According to the [SRA registry](https://github.com/awslabs/open-data-registry/blob/9e80aa3440d30163bb45dbfe3c39042e8eb22fdc/datasets/ncbi-sra.yaml), public metadata are available in bulk and updated daily under the policies of NCBI and the US National Institutes of Health (NIH). A recent copy may differ from the ENA snapshots used by the ATB team. For geographical comparisons we need the place and date of specimen collection. The submitting institution may be far from the collection site, and sequencing may have taken place much later.
### GenBank and RefSeq
Researchers submit sequences to [GenBank](https://www.ncbi.nlm.nih.gov/genbank/). At NCBI, curators maintain the reference records in RefSeq ([O’Leary et al., 2016](#ref-oleary-2016)). A GenBank assembly accession beginning with `GCA_` and the paired RefSeq accession beginning with `GCF_` can refer to the same isolate. The ATB team may also have assembled the genome of that isolate independently from the original reads. To distinguish the records we need the assembly identifier and version.

[O’Leary et al. (2024)](#ref-oleary-2024) describe [NCBI Datasets](https://github.com/ncbi/datasets). Readers can obtain public assembly packages in bulk without registering. The packages include metadata in JSON Lines format, with one record per line. Under the [NCBI data policy](https://www.ncbi.nlm.nih.gov/home/about/policies/), third parties may hold rights in submitted material.
### Genome Taxonomy Database
The GTDB curators group genomes into species clusters. [Parks et al. (2022)](#ref-parks-2022) describe how they relate these clusters to a tree of the evolutionary relationships among genomes. In [Release R232, dated 15 April 2026](https://github.com/Ecogenomics/gtdb.ecogenomic.org/blob/a5b8555d9ee18ca1ef621df160a3ff94b210befc/pages/stats/r232.vue), the curators recognised 189,801 bacterial species clusters. In their published counts they distinguish the chosen representatives from the full set of bacterial and archaeal genomes. The bacterial total includes genomes reconstructed from metagenomes and genomes from single cells as well as isolates.

From the tree of representatives we can see how species clusters are distributed across the phylogeny. To study variation within a species we need the full classification, which includes the assignments of the other members of each cluster.

The GTDB team distributes [bulk releases](https://gtdb.ecogenomic.org/downloads) of the taxonomy, trees and genome metadata through [public mirrors](https://github.com/Ecogenomics/gtdb.ecogenomic.org/blob/a5b8555d9ee18ca1ef621df160a3ff94b210befc/pages/downloads.vue) without registration. In the [licensing statement](https://github.com/Ecogenomics/gtdb.ecogenomic.org/blob/a5b8555d9ee18ca1ef621df160a3ff94b210befc/pages/licenses.vue) the authors specify the Creative Commons Attribution-ShareAlike licence (CC BY-SA 4.0) for the database and GPLv3 for GTDB-Tk.

In the [MultiTax table](https://github.com/pirovc/multitax/tree/5abbccd81a7b3f2d53e54999e28e7e438ca14e73/data/gtdb) the authors pair each GTDB lineage with an NCBI taxon identifier and indicate which genome represents the species. They omit the database prefix and version from the assembly accession. Matching a record to an ATB sample would require a separate correspondence between accessions.
#### Taxa represented only by environmental genomes
![Proportion of taxa at each rank in GTDB R232 represented only by isolates, only by environmental genomes, or by both](figures/gtdb-r232-genome-category-per-rank.svg)

*Sources of genomes in GTDB R232.* The GTDB team counted bacterial and archaeal taxa at each rank. Here the authors grouped metagenome-assembled genomes (MAGs) and single-amplified genomes, obtained from individual cells, as environmental genomes. [Original figure and definitions](https://github.com/Ecogenomics/gtdb.ecogenomic.org/blob/a5b8555d9ee18ca1ef621df160a3ff94b210befc/pages/stats/r232.vue), GTDB, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), reproduced unchanged.

Roughly half the genomes came from isolates (right). Yet about four fifths of the species clusters contained only environmental genomes (left). The difference arises because many isolates belong to a few species. Even if we included every available strain of those species, much of the taxonomic diversity in GTDB would remain unrepresented.
## Strains and their names
When researchers deposit the same strain in several culture collections, each collection assigns it a number. In a geographical study we may therefore encounter several deposit numbers for a single isolation event.
### StrainInfo
[Lissin et al. (2025)](#ref-lissin-2025) describe how the StrainInfo curators establish which designations refer to the same strain. In the Human Intestinal Bacteria Collection, for example, we can trace deposits of the same strain by a persistent identifier and a digital object identifier (DOI). The German Collection of Microorganisms and Cell Cultures (DSMZ) retains [earlier versions of each record](https://github.com/LeibnizDSMZ/StrainInfo/blob/124a7189defff86671d3bdc2e3ebe52f0ee501e5/strinf/frontend/src/md/about/info.mdx).

DSMZ publishes the strain data under the Creative Commons Attribution licence ([CC BY 4.0](https://github.com/LeibnizDSMZ/StrainInfo/blob/124a7189defff86671d3bdc2e3ebe52f0ee501e5/strinf/frontend/src/ts/constants/page/copy.ts)) and provides individual archives. Whether readers can obtain a bulk export remains unclear. The [contributing services](https://github.com/LeibnizDSMZ/StrainInfo/blob/124a7189defff86671d3bdc2e3ebe52f0ee501e5/strinf/frontend/src/md/about/services.mdx) include the Bacterial Diversity Metadatabase (BacDive) and the List of Prokaryotic names with Standing in Nomenclature (LPSN). A collection number recorded in all three services may have come from a single source.
### BacDive
BacDive curators ([Reimer et al., 2022](#ref-reimer-2022)) consult culture collections and the literature for descriptions of the traits of each strain and of the environment from which it was isolated. A researcher might ask whether a trait varies with the habitat from which a strain was isolated. To examine this relationship we would need both the original habitat and the laboratory conditions under which the trait was measured for the same strain.

In the [BacDive documentation](https://github.com/LeibnizDSMZ/bacdive-api/tree/22c1f765646933a9cb27b77103bb90373f48bf0e), the curators describe how readers can export search results as tables and retrieve several records at once through version 2 of the application programming interface (API) without registering. The [terms of use](https://bacdive.dsmz.de/about) apply. Permission to redistribute the full collection remains unclear.
### Curated isolate records
The Bacterial and Viral Bioinformatics Resource Center (BV-BRC) incorporates the earlier PATRIC resource ([Olson et al., 2023](#ref-olson-2023)). Here we may encounter a GenBank record again, with [additional host and phenotype information](https://github.com/BV-BRC/BV-BRC-Docs/blob/master/docroot/quick_references/organisms_taxon/genome_metadata.md). For [bulk downloads](https://github.com/BV-BRC/BV-BRC-Docs/blob/master/docroot/quick_references/ftp.rst) users can sign in as anonymous guests. Terms of reuse may differ among contributions.

In their July 2026 snapshot the [BacCurate](https://github.com/ELTEbioinformatics/BacCurate) authors report about 1.5 million BioSample records from selected bacterial taxa. They used rules to standardise locations and dates and a language model to help classify the sources of isolates. When several habitats fall under one term in the standard vocabulary, we may need to consult the original descriptions to distinguish them. Both anonymous bulk access and the right to redistribute the collection remain uncertain for these [data](https://baccurate.org/).

A difference in name need not imply a difference in organism. The LPSN curators ([Parte et al., 2020](#ref-parte-2020)) document synonyms for taxonomic names. At PubMLST ([Jolley et al., 2018](#ref-jolley-2018)) researchers describe how they assign sequence types from variation at selected loci. Both the [LPSN API](https://github.com/LeibnizDSMZ/lpsn-api/tree/c15229e7d1a856bacbe7a8336739f77e79b87078) and the [PubMLST batch service](https://github.com/kjolley/BIGSdb_downloader) require registration. A survey restricted to sources available without registration would therefore omit both services.
## Comparing collections of isolates
Before comparing counts for two collections we need to establish which assemblies they share. From the published inventories we can also estimate the space a local copy would require. In the [May 2025 ATB inventory](https://github.com/AllTheBacteria/atb-cli/blob/cce6a82ac6b1a878cb3efb54aa760c74895cbfca/testdata/atb_agc_files.tsv), for example, each file contains a batch of assemblies compressed together. To count assemblies we need to know how many are in each file.
### Applications to the catalogue and phylogenomics
Even when we compare identical assemblies, the annotations may differ in the number of genes reported. The taxonomy we adopt also affects which species we can compare.
#### Differences between annotations
How often do the BakRep and ATB teams agree that a family is present yet report different numbers of copies? To address this question we would restrict the comparison to identical assemblies for which both teams reported the family. The number of such assemblies would be the denominator. With a common definition of the family, we could attribute any difference in copy number to differences in annotation of the same material. At most 661,384 assemblies are shared, even before we exclude those for which annotation failed.
#### Species assignments and tree topology
A tip in the ATB tree represents a sample. A tip in the GTDB reference tree represents a species cluster. Several ATB samples may belong to one cluster, and the GTDB curators may divide a named species among several clusters. We need to know how the samples correspond to the clusters before we can compare the branching patterns of the two trees.

![GTDB R232 species representatives with unchanged, newly supplied or differing names at each rank relative to NCBI](figures/gtdb-r232-ncbi-species-comparison.svg)

*Comparison of GTDB and NCBI names for species representatives.* The GTDB curators call the addition of a previously missing name a passive change and the replacement of one name by another an active change. [GTDB R232, original definitions and figure](https://github.com/Ecogenomics/gtdb.ecogenomic.org/blob/a5b8555d9ee18ca1ef621df160a3ff94b210befc/pages/stats/r232.vue), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), reproduced unchanged.

Most differences in the species column arose because the GTDB curators supplied a name where NCBI had none. Simply adding a label leaves the correspondence between gene copies and species intact. Splitting one species into two clusters can change which copies we assign to the same species.

We could use [guenomu](https://github.com/leomrtns/guenomu/blob/033bd1c94db14ef17e547c5f4d2ddc9305e919ac/README.md) to estimate species trees under each assignment and compare support for clades whose membership stays the same. In guenomu the species names are read from the tip labels. We could check for accidental matches by comparing the names read from the labels with a separate record of the species we intended to assign to each copy.

For a family with a published gene tree we could use [genefam-dist](https://github.com/leomrtns/genefam-dist/tree/a49679cbc10c28843ddb285f3e58caa86466072b) to measure the distance from that tree to each of the ATB and GTDB trees. We would restrict the comparison to taxa matched across all three trees. If the two reference trees differ only in the placement of taxa missing from the family, the relationships among the remaining taxa may be identical. For this reason we would report the number of taxa in each comparison alongside the distance.

On a published tree we could display the source of each assembly and the status of its name as separate annotations, using the Interactive Tree Of Life (iTOL, [Letunic and Bork, 2021](#ref-letunic-2021)). We could then ask whether branches on which many names were previously missing also contain a high proportion of genomes reconstructed from environmental samples.
## References
<a id="ref-barrett-2012"></a>Barrett et al. (2012). BioProject and BioSample databases at NCBI: facilitating capture and organization of metadata. *Nucleic Acids Research*. [doi:10.1093/nar/gkr1163](https://doi.org/10.1093/nar/gkr1163)

<a id="ref-blackwell-2021"></a>Blackwell et al. (2021). Exploring bacterial diversity via a curated and searchable snapshot of archived DNA sequences. *PLOS Biology 19, e3001421*. [doi:10.1371/journal.pbio.3001421](https://doi.org/10.1371/journal.pbio.3001421)

<a id="ref-fenske-2024"></a>Fenske et al. (2024). [BakRep collection of bacterial assemblies and annotations]. *Microbial Genomics 10, 001305*. [doi:10.1099/mgen.0.001305](https://doi.org/10.1099/mgen.0.001305)

<a id="ref-hunt-2024"></a>Hunt et al. (2024). [AllTheBacteria, bacterial isolate genomes from public sequencing archives]. *bioRxiv, preprint*. [doi:10.1101/2024.03.08.584059](https://doi.org/10.1101/2024.03.08.584059)

<a id="ref-jolley-2018"></a>Jolley et al. (2018). Open-access bacterial population genomics: BIGSdb software, the PubMLST.org website and their applications. *Wellcome Open Research 3, 124*. [doi:10.12688/wellcomeopenres.14826.1](https://doi.org/10.12688/wellcomeopenres.14826.1)

<a id="ref-kramer-2026"></a>Kramer et al. (2026). [Panmap and placement in a pangenome mutation-annotated network]. *bioRxiv, preprint, version 2*. [Source](https://www.biorxiv.org/content/10.64898/2026.03.29.711974v2)

<a id="ref-leinonen-2011"></a>Leinonen, R., Sugawara, H. and Shumway, M. (2011). The sequence read archive. *Nucleic Acids Research 39, D19–D21*. [Source](https://pmc.ncbi.nlm.nih.gov/articles/PMC3013647/)

<a id="ref-letunic-2021"></a>Letunic and Bork (2021). Interactive Tree Of Life (iTOL) v5: an online tool for phylogenetic tree display and annotation. *Nucleic Acids Research*. [doi:10.1093/nar/gkab301](https://doi.org/10.1093/nar/gkab301)

<a id="ref-lissin-2025"></a>Lissin et al. (2025). StrainInfo—the central database for linked microbial strain identifiers. *Database*. [doi:10.1093/database/baaf059](https://doi.org/10.1093/database/baaf059)

<a id="ref-moustafa-2020"></a>Moustafa and Planet (2020). WhatsGNU: a tool for identifying proteomic novelty. *Genome Biology 21, 58*. [doi:10.1186/s13059-020-01965-w](https://doi.org/10.1186/s13059-020-01965-w)

<a id="ref-oleary-2016"></a>O’Leary et al. (2016). Reference sequence (RefSeq) database at NCBI: current status, taxonomic expansion, and functional annotation. *Nucleic Acids Research*. [doi:10.1093/nar/gkv1189](https://doi.org/10.1093/nar/gkv1189)

<a id="ref-oleary-2024"></a>O’Leary et al. (2024). Exploring and retrieving sequence and metadata for species across the tree of life with NCBI Datasets. *Scientific Data 11, 732*. [doi:10.1038/s41597-024-03571-y](https://doi.org/10.1038/s41597-024-03571-y)

<a id="ref-olson-2023"></a>Olson et al. (2023). [Bacterial and Viral Bioinformatics Resource Center (BV-BRC)]. *Nucleic Acids Research*. [doi:10.1093/nar/gkac1003](https://doi.org/10.1093/nar/gkac1003)

<a id="ref-parks-2022"></a>Parks et al. (2022). GTDB: an ongoing census of bacterial and archaeal diversity through a phylogenetically consistent, rank normalized and complete genome-based taxonomy. *Nucleic Acids Research*. [doi:10.1093/nar/gkab776](https://doi.org/10.1093/nar/gkab776)

<a id="ref-parte-2020"></a>Parte et al. (2020). List of Prokaryotic names with Standing in Nomenclature (LPSN) moves to the DSMZ. *International Journal of Systematic and Evolutionary Microbiology 70, 5607–5612*. [doi:10.1099/ijsem.0.004332](https://doi.org/10.1099/ijsem.0.004332)

<a id="ref-reimer-2022"></a>Reimer et al. (2022). BacDive in 2022: the knowledge base for standardized bacterial and archaeal data. *Nucleic Acids Research*. [doi:10.1093/nar/gkab961](https://doi.org/10.1093/nar/gkab961)

<a id="ref-sanderson-2022"></a>Sanderson (2022). Taxonium, a web-based tool for exploring large phylogenetic trees. *eLife 11, e82392*. [doi:10.7554/eLife.82392](https://doi.org/10.7554/eLife.82392)

<a id="ref-walia-2026"></a>Walia et al. (2026). [PanMAN and the representation of pangenomes by mutation-annotated networks]. *Nature Genetics*. [doi:10.1038/s41588-025-02478-7](https://doi.org/10.1038/s41588-025-02478-7)
