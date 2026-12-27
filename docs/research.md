# Which copy represents a lineage?
Some bacteria have several copies of a ribosomal RNA gene. In a gene tree, one copy may cluster with sequences from one species and another copy with sequences from a different species. Which species is more closely related to the bacterium? If we kept just one copy per genome, our answer might depend on which copy we chose. With both copies we can investigate why their histories appear to differ.

Researchers often use ribosomal RNA genes to identify bacteria. The properties of a gene that make it useful for identification may have little bearing on how well we can reconstruct the history of a group of species. We can examine this distinction by comparing published trees for different parts of the same ribosomal genes. We can also ask when the extra copies arose.
## Identifying a species and resolving its relatives
We might identify every member of a species correctly from the sequence of a marker and still know very little about the relationships among those individuals. Even if we could identify all the species in the collection just as reliably, we would still need to establish the order in which they diverged.

[de Oliveira Martins et al. (2020)](#ref-deoliveiramartins-2020) compared trees inferred from short stretches of the bacterial 16S ribosomal RNA gene with trees inferred from longer stretches of the ribosomal operon. An operon is a group of genes transcribed together. In the reference genomes they examined, the authors could generally distinguish named groups more readily when they included both the 16S and the 23S genes.

But in some *Pseudomonas* genomes the authors found that one copy of the operon clustered with strains of one species and another copy with strains of a different species. With the longer sequences they could distinguish the copies more readily. They could also see how much the apparent relationships depended on which copy they chose.
### Comparing copies by the order of neighbouring genes
When a gene occurs several times in a genome, we can often distinguish the copies by the genes that flank them. If we find the same flanking families in other genomes, we have a reason to compare the copies at those positions.

There is a limit to what we can infer from gene order. If the whole stretch of DNA was duplicated, the two copies could have exactly the same neighbours. We therefore need to know how often the whole arrangement occurs in each genome.

Consider a group of neighbouring genes whose order is conserved. If we used each gene in turn as a marker, would we infer the same position for a lineage? This question is relevant to the choice of markers in [Phylobarcode](https://github.com/leomrtns/phylobarcode/tree/99bc10ee166003c852a70b3d28fc1e22ae8fdd85). When we estimate a tree from a long stretch of sequence, we may find strong support for a branch even if most of the evidence comes from a single gene. To find out how much each gene contributes, we could compare published trees for the individual genes on the same set of genomes.

We would also want to know which genomes we had to exclude. If we required the whole region to be intact, we might exclude most of the members of one lineage. We could use a more inclusive species tree to see whether this had happened and judge how widely our conclusions apply.
## Three histories behind a gene tree
We can describe the history of a gene at three levels. In a *species tree* we represent the divergence of the species. In a *locus tree* we trace the appearance of new copies by duplication and the loss of copies from genomes. In a *gene tree* we trace the ancestry of the particular sequences we sampled.

To see why these histories can differ, consider three populations that separated in quick succession. Trace one sequence from each population back in time. We may reach the common ancestral population of all three before any two of the sequences share an ancestor. At that point any pair of sequences could be the first to share an ancestor, even if two of the populations separated more recently than the others. This is an example of *incomplete lineage sorting*.

[Mallo et al. (2014)](#ref-mallo-2014) explain why these distinctions matter when we use a gene tree to infer orthology, the relationship between genes whose lineages separated at speciation. In their simulation program SimPhy, [Mallo et al. (2016)](#ref-mallo-2016) represented all three histories explicitly. For genomes in a public collection we usually know the positions of the copies much better than we know the history of the loci. We can record those positions even when we disagree about the history.
### Does the choice of copy change the preferred tree?
Suppose two proposed species trees differ only in the position of one lineage. If we have no sequence from that lineage for a particular family, we may obtain exactly the same score for both trees. Counting this tie as evidence for either position would give disproportionate weight to families with gaps in the sampling.

[de Oliveira Martins, Maskell and Dessimoz (undated)](#ref-deoliveiramartins-undated) describe how to compare many gene families with a common set of reference trees. For each family they summarise the comparisons in a list of scores called a *signature*. For each score they specify which reference tree they used and how they measured the disagreement with the gene tree.

Using [genefam-dist](https://github.com/leomrtns/genefam-dist/blob/cad0932921bf55d241d4c3d9eb5301c39dd059e9/docs/README.md), we could ask how often we reverse the order of the scores for two proposed species trees by exchanging one ribosomal copy for another. We would consider only sets of taxa for which we can distinguish the two trees. For each genome with several copies, we would vary the choice of copy in that genome alone and keep the representatives of the other genomes fixed.

Among the genomes with several copies, in what proportion would we see at least one reversal? We would count each genome just once, even if several exchanges reversed the order of the scores. We would record ties separately.

Why might we prefer a different tree after a change of copy? To reconcile a gene tree with a species tree we can ask how many duplications or losses we would need to explain the observed distribution of copies. With the [reconciliation routines in Curupixá](https://github.com/leomrtns/curupixa/blob/3469e6c40c8fe79b8a0e9f063d9c86c0ae996266/docs/reconciliation.md) we could locate the branches on which the minimum number of events changed. If the difference disappeared when we chose another plausible root for the gene tree, our interpretation would depend on the position of that root. From the minimum number alone we could not tell which events had actually occurred.
### Can extra copies help place the root?
If we move the root of a species tree, the branches of the unrooted tree remain the same but the order in which we infer ancestral events can change. After a gene duplication, for example, we may have to infer more losses under one root than under another to account for the copies that survive today. We might therefore distinguish two possible roots with families that have undergone duplication even when we could not do so with single-copy families alone.

Using families with multiple copies from the PhyloToL collection, [Cerón-Romero et al. (2022)](#ref-ceron-romero-2022) compared proposed roots of the eukaryotic tree. They sampled a wide diversity of microbial eukaryotes. Their preferred root separated the opisthokonts, which include fungi and animals, from the other eukaryotes.

The authors also examined how their conclusions depended on the inclusion of lineages that had lost many genes. In a comparison of microbial genomes, the same concern arises when some groups have unusually small genomes.

With [guenomu](https://github.com/leomrtns/guenomu/tree/033bd1c94db14ef17e547c5f4d2ddc9305e919ac) we could ask whether we infer a different root when we retain multiple copies. For each proposed root we would estimate its *posterior probability*, the probability of that root given the gene trees and our model. In this model we can account for uncertainty in the gene trees and include different sets of species in different families ([de Oliveira Martins et al. 2016](#ref-deoliveiramartins-2016), [de Oliveira Martins and Posada 2017](#ref-deoliveiramartins-2017)).

For each family we would compare the same species twice, once with all the copies and once with one representative per species. We could then repeat the second comparison with different representatives to see how much the result depended on the choice of copy.
## Copy number as a trait
So far we have considered how the choice of copies affects our estimate of the species tree. We could also start with a tree inferred from other gene families. When in the history of a particular lineage did its members come to have several copies of the ribosomal operon?

We could start with two possible states for each genome, one complete operon or several. If we can see just one copy in a fragmented assembly, we may be unable to decide between these states because another copy might be missing from the assembly. Even with complete assemblies, we would face a separate problem if the isolates of a species differed in copy number. We would lose that variation by assigning the whole species a single state.
### Reconstructing ancestral copy numbers
For lineages in which we know the states of the present-day genomes, we could use [Obuina](https://github.com/leomrtns/obuina/blob/9658fa9123ef8c32211feb5ff85be0f06706b93c/docs/tutorial-discrete.md) to reconstruct ancestral states in two ways. Under parsimony we would ask which states are compatible with the fewest changes along the tree. Under a model in which the rates of change in the two directions are equal, we could estimate the probability of each state at an ancestral node, taking branch lengths into account.

In both cases we would be distinguishing only between one copy and several. We could not detect a change from two copies to five, for example, because we would have assigned both genomes the same state.

How sensitive would our conclusion be to the species tree we chose? We could repeat the reconstruction on several plausible trees. First we would report the proportion of trees in which the descendants of interest form a clade, a group consisting of an ancestor and all its descendants. Then, for those trees alone, we would report the support for several copies in that ancestor. For example, we might be quite confident that the ancestor had several copies if the species formed a clade, yet uncertain whether they formed a clade at all.
## References
<a id="ref-ceron-romero-2022"></a>Cerón-Romero, M. A., Fonseca, M. M., de Oliveira Martins, L., Posada, D. and Katz, L. A. (2022). Phylogenomic Analyses of 2,786 Genes in 158 Lineages Support a Root of the Eukaryotic Tree of Life between Opisthokonts and All Other Lineages. *Genome Biology and Evolution 14, evac119*. [doi:10.1093/gbe/evac119](https://doi.org/10.1093/gbe/evac119)

<a id="ref-deoliveiramartins-2016"></a>de Oliveira Martins, L., Mallo, D. and Posada, D. (2016). A Bayesian Supertree Model for Genome-Wide Species Tree Reconstruction. *Systematic Biology 65, 397–416*. [doi:10.1093/sysbio/syu082](https://doi.org/10.1093/sysbio/syu082) · [Study notes](https://github.com/leomrtns/guenomu/blob/033bd1c94db14ef17e547c5f4d2ddc9305e919ac/docs/papers/paper001_guenomu.md#empirical-benchmark)

<a id="ref-deoliveiramartins-2017"></a>de Oliveira Martins, L. and Posada, D. (2017). Species Tree Estimation from Genome-Wide Data with guenomu. *Methods in Molecular Biology 1525, 461–478*. [doi:10.1007/978-1-4939-6622-6_18](https://doi.org/10.1007/978-1-4939-6622-6_18)

<a id="ref-deoliveiramartins-2020"></a>de Oliveira Martins, L., Page, A. J., Mather, A. E. and Charles, I. G. (2020). Taxonomic resolution of the ribosomal RNA operon in bacteria: implications for its use with long-read sequencing. *NAR Genomics and Bioinformatics 2, lqz016*. [doi:10.1093/nargab/lqz016](https://doi.org/10.1093/nargab/lqz016)

<a id="ref-deoliveiramartins-undated"></a>de Oliveira Martins, L., Maskell, S. and Dessimoz, C. (undated). Landmark embeddings of multi-copy gene family trees. *Manuscript*. [Source](https://github.com/leomrtns/genefam-dist/blob/cad0932921bf55d241d4c3d9eb5301c39dd059e9/docs/ms001/phylosignal.pdf)

<a id="ref-mallo-2014"></a>Mallo, D., de Oliveira Martins, L. and Posada, D. (2014). Unsorted Homology within Locus and Species Trees. *Systematic Biology 63, 988–992*. [doi:10.1093/sysbio/syu050](https://doi.org/10.1093/sysbio/syu050)

<a id="ref-mallo-2016"></a>Mallo, D., de Oliveira Martins, L. and Posada, D. (2016). SimPhy: Phylogenomic Simulation of Gene, Locus, and Species Trees. *Systematic Biology 65, 334–344*. [doi:10.1093/sysbio/syv082](https://doi.org/10.1093/sysbio/syv082)
