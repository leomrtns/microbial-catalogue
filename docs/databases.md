# Coverage, access and reuse
The largest collection by number of sequences may cover a narrow range of habitats. The most diverse collection by number of named species may tell us little about variation within a species. For a comparison of databases we therefore start with the population sampled and the unit counted.

For a comparison of gene families within a species, the assemblies in AllTheBacteria (ATB) and their Bakta annotations preserve variation among isolates. We can link copies of a gene to the assembly, retain the original sample records and choose representatives later for a particular phylogeny. This matters most for species that dominate the public archives.

Two collections offer useful comparisons. PanGBank counts the families present in multiple copies in each assembly. Microbiome Datahub links predicted proteins to environmental genomes and their habitats. Its authors list the links separately from the sequences, so we can examine membership without storing another copy of every sequence.

Biosynthetic gene clusters describe the physical neighbourhood of individual gene copies. ATB reports predicted regions for release 0.2 and the August 2024 increment. MIBiG links experimentally characterised clusters to compounds and published measurements of their activity.

For a broader survey of habitats, Logan extends coverage to mixed samples in which the organism contributing a gene may be unknown. The gut catalogues provide more precise information about host and sampling site. For isolates with clinical measurements, the EMBL-EBI Antimicrobial Resistance (AMR) Portal also records how laboratories interpreted their observations.

We consider only sources available without personal credentials. Each entry gives the terms for the relevant files where we could establish them. We exclude products with restricted reuse and flag those whose terms remain unclear.
## Comparing coverage
A collection can grow because more samples were collected or because the authors distinguished more sequences within each sample. Only the first change extends the sampling effort.
### Comparing gene catalogues
In the pig gut study of [Chen et al. (2021)](#ref-chen-2021), changing the clustering criterion altered the number of entries by a factor of almost seven for the same material. Differences of this magnitude complicate comparisons of gene richness across habitats.

| Collection | Material sampled | What the authors counted |
| --- | --- | --- |
| GMGC | 13,174 metagenomes across 14 habitats | 303 million nucleotide clusters and about 32 million protein families |
| Tibetan Plateau | 498 aquatic metagenomes | 296 million non-redundant genes, with separate tables for genome membership and UniRef50 annotations |
| RGMGC | 370 samples across seven ruminant species | About 154 million non-redundant genes across ten parts of the digestive tract |
| PIGC | 787 pig gut metagenomes | From 7.25 to 48.7 million entries for the same material, depending on the clustering criterion |
| ICRGGC | 805 chicken gut metagenomes | About 16.6 million genes and 12,339 reconstructed genomes |
| Mouse gut | 184 mice in the study by Xiao and colleagues | About 2.6 million non-redundant genes. The Sanger MGBC counts genomes and species in a separate collection. |

The separate deposits of [Feng et al. (2021)](#ref-feng-2021) for the chicken gut offer a comparison that will fit on a laptop. The authors deposited the gene catalogue and the reconstructed genomes separately under CC BY 4.0. A useful first measurement is the proportion of gene records that can be traced to a particular locus in an assembly. The remaining records may still provide evidence of an association with the host.
### Storage on a laptop
Consider a laptop with a 6 TB external USB disk. How much room would remain for other collections if we kept the ATB archives on that disk? The sizes refer to compressed downloads, except where the source gives only a file size.

| Collection | Material | Size | Basis |
| --- | --- | ---: | --- |
| OMDB | Links between genomes, samples and studies | 8 MB | Independent inventory |
| Forde group | Metadata for the full ATB 202408 collection | [Input size](results.md#reproducing-the-counts) | Compressed export |
| GEM | Metadata for reconstructed genomes from several environments | 12.4 MB | Independent inventory |
| ICRGGC | Gene catalogue and genome collection, respectively | 4.3 and 7.8 GB | Independent inventory |
| Microbiome Datahub | Links between proteins and assemblies | 7 GB | Independent inventory |
| Logan v1.2 | Run inventory with SRA metadata | 11 GB | Authors |
| Microbiome Datahub | Predicted proteins | 79 GB | Independent inventory |
| ATB 0.2 | Assemblies grouped for compression | 89 GB | Authors |
| HRGM2 | Gut genomes before dereplication | 179 GB | Independent inventory |
| Logan50 | Representatives and one direction of the membership tables | [Worked estimate](inventories.md#counting-the-cost-of-membership) | Calculated from published sizes |
| ATB 0.2 and 2024-08 | Bakta annotations | 1.6 TB | Authors |
| mOTUs DB 4.0 | Genome archive | 2.7 TB | Independent inventory |
| Logan v1.2 | All contigs | 684 TB | Authors |

The three smallest tables together occupied about 33 MB in the December 2026 comparison. They describe different aspects of a sample. The Ocean Microbiomics Database (OMDB) links genomes to sampling events. The Forde group supplies country and year for isolates. Genomes from Earth’s Microbiomes (GEM) describes habitat and genome quality.

The ATB annotations and the smaller Logan50 selection together occupy about 3 TB. A second copy of both during conversion would approach the nominal capacity of the disk, even before allowing for the assemblies and the catalogue itself.
### Overlap between collections
The same isolate can appear in several databases under different identifiers. Before adding the counts from two collections we need to establish how the authors obtained the records.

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

[Speth et al. (2025)](#ref-speth-2025) brought several of these sources together in [GlobDB](https://globdb.org/). The [Phylogenize2 authors](https://github.com/pbradleylab/phylogenize/blob/cfb73417131e7f06f8cb3b243ee4c838f93a5018/README.md) list 306,261 species in their [derived reference for GlobDB 226](https://doi.org/10.5281/zenodo.19607691), including material from GTDB, mOTUs, SPIRE, GEM, HRGM2 and several MGnify catalogues. The derived tables are available in bulk on Zenodo. Reuse terms for the combined inputs remain unclear.

A species representative may lack a family found in other isolates of the same species. Where the assembly accessions overlap, we can measure how often a family would disappear from a survey based on GlobDB representatives. This comparison requires both the representative’s identity and the membership of its species cluster.
## Access and redistribution
A download suitable for a local comparison may be unsuitable for inclusion in a published catalogue. The distinction applies even within a single collection. The Forde group’s ATB metadata can be retrieved anonymously, but the cited revision gives no explicit terms for redistributing individual records. We publish aggregate counts and the checksums needed to identify the source. For the MITE cross-references, the authors’ CC0 dedication also permits sharing the projected records.

A second distinction concerns what a download contains. A representative sequence may be available without the table that relates it to the original samples. A study of occurrence by habitat needs that correspondence. The size and availability of the membership table can therefore determine whether a collection is usable, even when its representatives fit comfortably on a laptop.
### Sources and limits
The figures in this comparison refer to a survey of project documentation and public inventories up to 15 December 2026, including the [independent inventory of metagenomic collections](https://github.com/inspirewind/awesome-mag/tree/de1ab0cbaa0ad7e9a260be6aeacb70cf5479dac5/sources). This selective review reports published sizes and access routes. The checks in Part IV cover the Forde table and selected inventories. No transfer of the full set of assemblies or annotations was needed for those checks.

The inventory examples use Python 3 with the standard library or Bash with standard Unix utilities.
## Applications to the catalogue and phylogenomics
Two families may occur in equally many ATB assemblies. One may be confined to a few intensively sampled species and the other distributed across many genera. For each family we would report the number of species represented alongside the number of assemblies. Assemblies identical across the selected families can share a catalogue entry while retaining each specimen’s date, location and source, including conflicting descriptions.

[guenomu](https://github.com/leomrtns/guenomu/tree/033bd1c94db14ef17e547c5f4d2ddc9305e919ac) can estimate the support for relationships among species shared by the two groups of families. In the [hierarchical Bayesian model of de Oliveira Martins, Mallo and Posada (2016)](#ref-deoliveiramartins-2016), each family can have its own set of species and several copies per species. Each tip in the published gene trees needs a species assignment.

[genefam-dist](https://github.com/leomrtns/genefam-dist/tree/a49679cbc10c28843ddb285f3e58caa86466072b) can identify families whose gene trees distinguish alternative placements of a lineage. The *tree signal* of a family is a vector of scores relative to a common set of reference trees. Small distances to every reference may reflect sparse sampling of the taxa on which the trees disagree.

[ASTRAL-Pro](https://github.com/chaoszhang/A-pro) and ASTRAL-Pro 2 ([Zhang and Mirarab, 2022](#ref-zhang-2022)) consider sets of four species in the presence of paralogy. A family with thousands of copies confined to three species contributes no such comparison.
## References
<a id="ref-chen-2021"></a>Chen et al. (2021). [Pig gut genes and metagenome-assembled genomes]. *Nature Communications*. [doi:10.1038/s41467-021-21295-0](https://doi.org/10.1038/s41467-021-21295-0)

<a id="ref-deoliveiramartins-2016"></a>de Oliveira Martins, L., Mallo, D. and Posada, D. (2016). A Bayesian Supertree Model for Genome-Wide Species Tree Reconstruction. *Systematic Biology 65, 397–416*. [doi:10.1093/sysbio/syu082](https://doi.org/10.1093/sysbio/syu082) · [Study notes](https://github.com/leomrtns/guenomu/blob/033bd1c94db14ef17e547c5f4d2ddc9305e919ac/docs/papers/paper001_guenomu.md#empirical-benchmark)

<a id="ref-feng-2021"></a>Feng et al. (2021). [Integrated chicken gut gene catalogue and reconstructed genomes]. *Communications Biology*. [doi:10.1038/s42003-021-02827-2](https://doi.org/10.1038/s42003-021-02827-2)

<a id="ref-speth-2025"></a>Speth et al. (2025). [GlobDB, a combined reference for microbial genomes]. *Bioinformatics Advances*. [doi:10.1093/bioadv/vbaf280](https://doi.org/10.1093/bioadv/vbaf280)

<a id="ref-zhang-2022"></a>Zhang, C. and Mirarab, S. (2022). ASTRAL-Pro 2: ultrafast species tree reconstruction from multi-copy gene family trees. *Bioinformatics*. [doi:10.1093/bioinformatics/btac620](https://doi.org/10.1093/bioinformatics/btac620)
