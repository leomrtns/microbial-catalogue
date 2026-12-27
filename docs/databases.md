# Coverage, access and reuse
Which collection covers the diversity we want to study? We can assemble a very large collection of sequences from just a few habitats. We can also sample many species and learn almost nothing about variation within any one species if we take only a single isolate from each. Before comparing the sizes of two collections we need to know what the researchers sampled and what they counted.

To study variation in gene families within a species, for instance, we could compare genome assemblies from AllTheBacteria (ATB) using the annotations made with Bakta. We can trace individual copies of a gene to the assembly in which they occur and keep the records for the original samples. For species with many isolates in public archives, we may later want to select just a few representatives to estimate a phylogeny. We could make that selection separately for each study.

The authors of PanGBank report how many gene families occur in multiple copies in each assembly. To investigate where the organisms lived, we can consult collections such as Microbiome Datahub. Here the authors list the genomes in which each protein was predicted and describe the habitats from which the genomes were recovered. We can download the tables separately from the sequences and examine the links without storing another copy of every sequence.

For some questions we need to know which genes occur together on the chromosome. For example, neighbouring genes may be involved in the production of a particular compound. The ATB team have reported predictions of such *biosynthetic gene clusters* for release 0.2 and the August 2024 increment. In MIBiG, curators link experimentally characterised clusters to the compounds produced and to published measurements of their biological activity.

In Logan we can compare sequences from a wider range of habitats. For mixed samples we may know the habitat even when we cannot identify which organism contributed a gene. For the gut microbiome we can often find more precise information about the host and the site sampled in a catalogue devoted to that habitat. For isolates with clinical measurements, we can consult the EMBL-EBI Antimicrobial Resistance (AMR) Portal to find out how the laboratories interpreted their observations.

For this comparison we selected sources that we could consult without personal credentials. We excluded products with known restrictions on reuse. Where we could establish the terms for the files in question we give them below or in the chapter on the collection. We indicate where those terms remain unclear.
## Comparing coverage
If one catalogue contains twice as many entries as another, did the authors examine more samples? They may simply have distinguished more sequences in each sample. To interpret the counts we need to know how the authors decided whether to assign two sequences to the same entry.
### Comparing gene catalogues
Consider the pig gut metagenomes studied by [Chen et al. (2021)](#ref-chen-2021). By changing the criterion for grouping similar sequences into clusters, the authors obtained counts that differed by a factor of almost seven for exactly the same samples. Even when two authors use the term *non-redundant genes*, they may have applied different criteria for treating sequences as copies of the same gene. We cannot attribute a difference in gene counts to habitat without first accounting for those criteria.

| Collection | Material sampled | What the authors counted |
| --- | --- | --- |
| Global Microbial Gene Catalogue (GMGC) | 13,174 metagenomes across 14 habitats | 303 million clusters of nucleotide sequences and about 32 million protein families |
| Tibetan Plateau Microbial Catalog | 498 aquatic metagenomes | 296 million non-redundant genes. Separate tables list the genomes in which the genes occur and their assignments to UniRef50 protein clusters. |
| Ruminant gut catalogue (RGMGC) | 370 samples from seven ruminant species | About 154 million non-redundant genes across ten parts of the digestive tract |
| Pig Integrated Gene Catalog (PIGC) | 787 pig gut metagenomes | From 7.25 to 48.7 million entries, depending on the clustering criterion |
| Integrated Chicken Reference Genomes and Gene Catalog (ICRGGC) | 805 chicken gut metagenomes | About 16.6 million genes and 12,339 reconstructed genomes |
| Mouse gut | 184 mice in the study by Xiao and colleagues | About 2.6 million non-redundant genes. In the separate Sanger Mouse Gastrointestinal Bacteria Catalogue (MGBC), Beresford-Jones and colleagues counted genomes and species. |

For the chicken gut, [Feng et al. (2021)](#ref-feng-2021) deposited the gene catalogue and the genomes they reconstructed as separate downloads under CC BY 4.0. Both downloads would fit on a laptop with the space indicated in the next table. We could ask what proportion of the genes in the catalogue we can trace to a particular position in one of those genomes. Even if we cannot locate a gene in a reconstructed genome, we may still know the host from which the sample came.
### Storage on a laptop
Suppose we had a laptop with a 6 TB external USB disk. How much room would we have for other collections if we kept the ATB archives on that disk? In the table we give the size of the compressed download wherever the authors or the compilers of the independent inventory reported it. In other cases we give the file size as listed.

| Collection | Material | Size | Basis |
| --- | --- | ---: | --- |
| Ocean Microbiomics Database (OMDB) | Links between genomes, samples and studies | 8 MB | Independent inventory |
| Forde group | Metadata for the full ATB 202408 collection | [Input size](results.md#reproducing-the-counts) | Compressed export |
| Genomes from Earth’s Microbiomes (GEM) | Metadata for genomes reconstructed from several environments | 12.4 MB | Independent inventory |
| ICRGGC | Gene catalogue and genome collection | 4.3 GB for the genes and 7.8 GB for the genomes | Independent inventory |
| Microbiome Datahub | Links between proteins and assemblies | 7 GB | Independent inventory |
| Logan v1.2 | List of sequencing runs with metadata from the Sequence Read Archive (SRA) | 11 GB | Authors |
| Microbiome Datahub | Predicted proteins | 79 GB | Independent inventory |
| ATB 0.2 | Assemblies grouped for compression | 89 GB | Authors |
| Human Reference Gut Microbiome (HRGM2) | Gut genomes before similar genomes were grouped and representatives chosen | 179 GB | Independent inventory |
| Logan50 | Representative proteins and the tables of members sorted by cluster | [Worked estimate](inventories.md#counting-the-cost-of-membership) | Calculated from published sizes |
| ATB 0.2 and 2024-08 | Bakta annotations | 1.6 TB | Authors |
| mOTUs DB 4.0 | Genome archive | 2.7 TB | Independent inventory |
| Logan v1.2 | All contiguous stretches of assembled sequence (contigs) | 684 TB | Authors |

In December 2026 the reported sizes of the three smallest tables added up to about 33 MB. From the OMDB table we can trace a genome to a sampling event. In the Forde group’s table we can look up the country and year of collection for isolates where these details were recorded. For GEM we can examine the habitat of origin and the quality of each reconstructed genome.

The Logan50 authors distribute two versions of the tables of cluster members. The files sorted by cluster occupy less space than those sorted by protein. Even with the smaller files, we would need about 3 TB for the tables, the representative protein sequences and the ATB annotations. A second copy of those files during conversion would take us close to the nominal capacity of the disk, before we had allowed any space for the assemblies or the catalogue itself.
### Overlap between collections
Two groups may have assigned different identifiers to the same isolate. If we simply added the isolate counts from their databases, we would count that isolate twice. The examples below trace how researchers have used the same source material in different collections.

| Earlier material | Subsequent use | What the later source adds |
| --- | --- | --- |
| Blackwell and colleagues’ 661k assemblies | BakRep and ATB | For many of the same isolates we can compare how the two teams annotated and classified the genomes. |
| ATB 0.2 and 2024-08 | Forde group and WhatsGNU-ATB | The Forde group curated sample descriptions. In WhatsGNU-ATB we can look up the genomes in which an exact protein sequence occurs. |
| ATB assemblies and separately collected clinical records | EMBL-EBI AMR Portal | Where the identifiers agree, we can trace the measurements to the isolate tested. |
| Public sequencing runs | ATB and Logan | The two teams assembled some of the same material separately. The Logan team included a much wider range of samples. |
| Public metagenomes | SPIRE and Metalog | The SPIRE team reconstructed genomes. The Metalog team curated the descriptions of the samples. |
| Unified Human Gastrointestinal Genome collection (UHGG) | MGnify, HRGM and HumGut | The MGnify team distribute the catalogue. The HRGM team expanded its coverage and the HumGut authors selected representatives. |
| Species groups in the Genome Taxonomy Database (GTDB) | PanGBank | For each group we can look up the gene families present in its genomes and see which families occur next to one another. |
| Public metagenomes and collections of isolates | GMGC, Global Microbial small open reading frames Catalogue (GMSC) and catalogues for specific habitats | The authors used some of the same samples but differed in how they defined genes and proteins. |

[Speth et al. (2025)](#ref-speth-2025) brought several of these sources together in [GlobDB](https://globdb.org/). The [Phylogenize2 authors](https://github.com/pbradleylab/phylogenize/blob/cfb73417131e7f06f8cb3b243ee4c838f93a5018/README.md) list 306,261 species in the [reference collection they derived from GlobDB 226](https://doi.org/10.5281/zenodo.19607691). They included genomes from GTDB, mOTUs, SPIRE, GEM, HRGM2 and several MGnify catalogues. You can download the tables they produced in bulk from Zenodo. We could not establish the terms for reusing all the original collections together.

Suppose we examined only the representative genome of each species in GlobDB. How often would we miss a gene family present in other isolates of that species? To find out, we would need to identify both the representative and the other members of each species group. Where we can match assembly accessions between collections, we could compare the families in the representative with those in the whole group.
## Access and redistribution
Permission to download a file does not necessarily include permission to republish its contents. For example, anyone can download the Forde group’s ATB metadata anonymously. In the revision we used, however, the authors gave no explicit terms for redistributing individual records. We therefore publish aggregate counts and checksums with which readers can identify the source files.

For the cross-references in the Minimum Information about a Tailoring Enzyme (MITE) database, the authors released the data under CC0. We can therefore share the fields we extracted from individual records as well.

Even when we have permission to reuse the data, we may be unable to obtain the records we need. For instance, to compare the occurrence of a gene across habitats we must trace the gene back to the samples in which it occurred. We may be able to download a representative sequence for each cluster without the table of cluster members linking those sequences to the original samples. Even if the representatives fit comfortably on a laptop, that table may be too large to store locally.
### Sources and limits
We took the published sizes and information on access from a selection of project documentation and public inventories available up to 15 December 2026, including the [independent inventory of metagenomic collections](https://github.com/inspirewind/awesome-mag/tree/de1ab0cbaa0ad7e9a260be6aeacb70cf5479dac5/sources). In Part IV we describe what we checked in the Forde table and in selected inventories. For those comparisons we did not need to download the complete sets of assemblies or annotations.

You can run the inventory examples in Python 3 with the standard library or in Bash with standard Unix utilities, as indicated for each example.
## Applications to the catalogue and phylogenomics
Suppose two families occur in the same number of ATB assemblies. One might occur only in a few species sampled intensively, the other in many genera. For each family we would report the number of species represented as well as the number of assemblies. Where assemblies are identical across the selected families, we could store a single catalogue entry for them. We would still record when and where each specimen was collected, who supplied that information and any conflicting accounts.

Would we find as much support for a particular branch of the species tree if we considered only the widely distributed families? We could use [guenomu](https://github.com/leomrtns/guenomu/tree/033bd1c94db14ef17e547c5f4d2ddc9305e919ac) to compare support for relationships among species represented in both sets of families. For this we would need to know which species each tip in the published gene trees represents. In the [hierarchical Bayesian model of de Oliveira Martins, Mallo and Posada (2016)](#ref-deoliveiramartins-2016), the species represented can vary from family to family, and we can include several gene copies from each species.

With [genefam-dist](https://github.com/leomrtns/genefam-dist/tree/a49679cbc10c28843ddb285f3e58caa86466072b) we could ask which individual families are informative about the position of a lineage. For each family we would compare its gene tree with the same set of reference trees. The resulting list of scores, one for each comparison, is the *tree signal* of the family. If we find small distances to every reference tree, we should check how many of the species whose positions differ between trees occur in that family.

The distinction between species and copies matters for another reason. With [ASTRAL-Pro](https://github.com/chaoszhang/A-pro) and ASTRAL-Pro 2 ([Zhang and Mirarab, 2022](#ref-zhang-2022)) we can compare relationships among four species at a time, even in families with copies related by gene duplication. If all the copies of a family come from just three species, we cannot make a single such comparison, however many thousands of copies we have.
## References
<a id="ref-chen-2021"></a>Chen et al. (2021). [Pig gut genes and metagenome-assembled genomes]. *Nature Communications*. [doi:10.1038/s41467-021-21295-0](https://doi.org/10.1038/s41467-021-21295-0)

<a id="ref-deoliveiramartins-2016"></a>de Oliveira Martins, L., Mallo, D. and Posada, D. (2016). A Bayesian Supertree Model for Genome-Wide Species Tree Reconstruction. *Systematic Biology 65, 397–416*. [doi:10.1093/sysbio/syu082](https://doi.org/10.1093/sysbio/syu082) · [Study notes](https://github.com/leomrtns/guenomu/blob/033bd1c94db14ef17e547c5f4d2ddc9305e919ac/docs/papers/paper001_guenomu.md#empirical-benchmark)

<a id="ref-feng-2021"></a>Feng et al. (2021). [Integrated chicken gut gene catalogue and reconstructed genomes]. *Communications Biology*. [doi:10.1038/s42003-021-02827-2](https://doi.org/10.1038/s42003-021-02827-2)

<a id="ref-speth-2025"></a>Speth et al. (2025). [GlobDB, a combined reference for microbial genomes]. *Bioinformatics Advances*. [doi:10.1093/bioadv/vbaf280](https://doi.org/10.1093/bioadv/vbaf280)

<a id="ref-zhang-2022"></a>Zhang, C. and Mirarab, S. (2022). ASTRAL-Pro 2: ultrafast species tree reconstruction from multi-copy gene family trees. *Bioinformatics*. [doi:10.1093/bioinformatics/btac620](https://doi.org/10.1093/bioinformatics/btac620)
