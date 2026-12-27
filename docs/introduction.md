# Microbial genomics
Public collections now contain millions of microbial genomes. For some species we have a single genome assembly. For others we have thousands of assemblies from closely related isolates. The choice of a collection can therefore influence what we infer about the distribution and evolutionary history of a gene.

Consider a gene recorded from a hospital isolate and from a river sample. For the isolate we may know which organism carried the gene and where it lay in the assembly. For the river we may know the sampling site and the date in considerable detail, yet have little evidence about the organism from which the sequence came. Both records contribute to a description of the habitats in which the gene occurs. Only one may be suitable for a comparison of its distribution among named species.
## What a genome record represents
A sequencing archive preserves observations from an experiment. A genome collection contains reconstructions based on those observations. Several experiments may concern the same specimen, and two groups can assemble the same reads independently. A comparison of the resulting assemblies tells us something about reconstruction. To count independent observations we must go back to the samples.

An isolate collection such as AllTheBacteria ([Hunt et al., 2024](#ref-hunt-2024)) preserves variation among isolates of the same species. In a taxonomic reference collection we may prefer one representative of each lineage. A representative can place that lineage in a tree while lacking a gene found in many of its close relatives. The point at which we select representatives matters as much as the number we retain.

In a metagenome, DNA from many organisms is sequenced together. The fragments that can be assigned to a particular genome form a subset of the sample. A gene catalogue assembled directly from the fragments can therefore include sequences absent from every genome reconstructed from that sample. The Global Microbial Gene Catalogue of [Coelho et al. (2022)](#ref-coelho-2022) illustrates the geographical questions we can ask about such genes. In Logan we can examine a wide range of habitats at the level of individual sequencing runs. The collections of gut microbiomes show how the interpretation changes when we know the host and the precise site of sampling.
## What a gene record represents
The same stretch of DNA can appear in many assemblies. A sequence archive can store one copy with a list of its occurrences. A protein catalogue can combine several distinct coding sequences because they translate to the same protein. A family classification can combine proteins whose sequences differ. Each successive grouping obscures some distinctions that may matter for a study.

A pangenome describes the variation observed across a collection of genomes. Some representations record the families found together in each genome. Others retain the order of the sequences along a chromosome. This distinction becomes important when genes from different families occur together in a biosynthetic cluster. A list of families alone cannot tell us which copies were neighbours.

A clinical observation introduces a different unit again. Several measurements may refer to one isolate, and the same measurement may be reported in more than one database. A study of reporting practices and a study of isolate diversity would count these records differently.
## From coverage to comparison
For a survey of habitats we need to know how samples were collected and which organisms could be identified. For a comparison of gene histories we also need to know which copies were retained, how they were aligned and which species are represented in each tree. An apparent difference between habitats can arise when one collection includes every predicted copy and another retains only a representative of each group.

Each comparison calls for evidence at a particular scale. The distribution of an organism among habitats concerns samples. The history of a duplicated gene concerns individual copies. To move between the two we need to know which sample yielded a genome and which copy of the gene entered the comparison.

The distinction matters when we compare the histories of genes with the history of the organisms that carry them. A tree may contain several copies from a single species, or none. In the model of [de Oliveira Martins et al. (2016)](#ref-deoliveiramartins-2016), different families can contribute evidence about the same species tree even when the species represented differ from family to family.
## References
<a id="ref-coelho-2022"></a>Coelho et al. (2022). Towards the biogeography of prokaryotic genes. *Nature 601, 252–256*. [doi:10.1038/s41586-021-04233-4](https://doi.org/10.1038/s41586-021-04233-4) · [Study notes](https://github.com/BigDataBiology/big-data-biology_org/blob/d2f5596f5e4ffb6b587800274bf69da8a657f960/papers/2021_gmgc.md)

<a id="ref-deoliveiramartins-2016"></a>de Oliveira Martins, L., Mallo, D. and Posada, D. (2016). A Bayesian Supertree Model for Genome-Wide Species Tree Reconstruction. *Systematic Biology 65, 397–416*. [doi:10.1093/sysbio/syu082](https://doi.org/10.1093/sysbio/syu082) · [Study notes](https://github.com/leomrtns/guenomu/blob/033bd1c94db14ef17e547c5f4d2ddc9305e919ac/docs/papers/paper001_guenomu.md#empirical-benchmark)

<a id="ref-hunt-2024"></a>Hunt et al. (2024). [AllTheBacteria, bacterial isolate genomes from public sequencing archives]. *bioRxiv, preprint*. [doi:10.1101/2024.03.08.584059](https://doi.org/10.1101/2024.03.08.584059)
