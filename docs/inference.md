# Phylogenomic inference
Suppose two published gene trees favour different placements of a lineage. The species on either side of the disputed branch may be represented in only one of the trees. Before interpreting the difference as disagreement about evolutionary history, we need to establish which relationships each tree could distinguish.
## From loci to trees
For a family with paralogues, the correspondence between a tree tip and a particular occurrence determines whether that tip represents the copy inside a region of interest. Replacing all copies by a shared sequence identifier would lose that correspondence. Different gene trees can also share a history of transfer or inheritance through physical linkage.

We would retain the assignment of each tip to its species, the edition of the family classification and the alignment used to estimate the tree. The same tips may yield different trees under plausible alignments. A change in the classification can alter the tips themselves. The comparisons below describe questions we could put to published gene trees.
### What the software estimates
When we compare sequences, we first have to decide which positions correspond. A multiple alignment from MAFFT ([Katoh and Standley, 2013](#ref-katoh-2013)) represents one such proposal. A tree estimated with IQ-TREE ([Minh et al., 2020](#ref-minh-2020b)) describes the relationships among the sequences conditional on the alignment and the model of sequence evolution. A strongly supported split in the tree can disappear under another plausible alignment.

An orthology analysis asks a different question about the branching events. [Emms and Kelly (2019)](#ref-emms-2019) describe how OrthoFinder relates gene trees to a species tree to infer duplications and orthology. If the species tree has contributed to the gene assignments, the agreement of those assignments with the species tree has limited value as independent evidence for it.

Keeping the alignments and the tree estimates separate makes a useful comparison possible. If two published gene trees disagree, we can ask whether the disagreement persists when both include the same copies, whether the alignment changed and which assumptions about sequence evolution differed. An archive of family names alone leaves all three questions unanswered.
### Likelihood and the unobserved ancestors
For any one column of an alignment we usually observe the states at the tips of a tree. Many assignments to the ancestors could have produced those observations. The likelihood calculation sums over the possible assignments, weighting each according to the branch lengths and the model of change. Choosing the single most plausible ancestral sequence would discard the contributions from all the other possibilities.

[de Oliveira Martins, Mallo and Posada (2015)](#ref-deoliveiramartins-2015) explain how the pruning algorithm avoids enumerating every assignment. Once we know the likelihood of the observations in a subtree conditional on each state at its root, the rest of the calculation needs only those conditional values. This is why we can compare trees with many unobserved ancestors. The likelihood still depends on which positions we treated as corresponding in the first place.
## Identity across the chosen families
For the catalogue, two genomes agree across the selected families when the sequences within each family agree, including the number of copies of each sequence. Whether to compare coding DNA or translated proteins remains a scientific choice. Synonymous substitutions distinguish some genomes that would share an entry at the protein level. An unresolved assignment also needs to remain distinguishable from an observed absence.

Loci with identical sequences could share a sequence identifier in the catalogue. Each occurrence would still point to its original position in an assembly. We would keep the collection date and locality for every sample, including conflicting reports and their sources. When reads are placed on a pangenome mutation-annotated network (PanMAN), a separate record for each Panmap placement would link the sample to the reference PanMAN and identify the chosen node as a sampled genome or an inferred ancestor.

Among assemblies shared with PanGBank we can compare how many families occur in multiple copies on a common set of loci. A discrepancy may reflect fragmentation of a gene or a difference in family definition. An ancient duplication, for instance, may leave two groups at a recent ancestral level in OMA while all copies belong to one UniRef50 cluster. Keeping both assignments for each locus preserves the evidence for either interpretation.
## Linked gene histories
We could compare published trees in two ways. With **genefam-dist** we measure how far a gene tree lies from each of a common set of reference trees. With **guenomu** ([de Oliveira Martins et al., 2016](#ref-deoliveiramartins-2016)) we estimate a distribution of species trees given the gene trees and the correspondence between copies and species. The first comparison concerns the information in an individual family. The second concerns the joint interpretation of several families.

Genes in a biosynthetic cluster may share a history of inheritance or transfer. Agreement among their published gene trees could then reflect a single event. With **genefam-dist** we could measure the distances of these trees to the same candidate species trees. We could then assess how often linked families favour the same alternative topology compared with families at dispersed loci.

With **guenomu** we could measure how posterior support for that topology changes when we omit the whole neighbourhood. For comparison we could omit the same number of dispersed families, matched as closely as possible for taxon coverage, copy number and tree resolution. Both comparisons require a record of which copies entered each tree, particularly when only one paralogue belongs to the cluster.
### Can a single gene have several histories?
A tree for a whole gene summarises the evidence across its length. Recombination can give different parts of that gene different histories. Two short intervals can also favour different trees simply because few sites distinguish the alternatives. How much weight should we give a change in the preferred tree?

[de Oliveira Martins, Leal and Kishino (2008)](#ref-deoliveiramartins-2008) related the prior probability of adjacent genealogies to the distance between their topologies. The number of possible neighbours depends on the distance. As [de Oliveira Martins and Kishino (2010)](#ref-deoliveiramartins-2010) explain, assigning a probability to a particular tree and assigning a probability to the set of trees at a given distance are different choices.

This distinction suggests a comparison with genefam-dist. For published trees from different intervals of the same gene, we could examine whether the same alternative species relationships account for the disagreement in each interval. A change in the preferred relationship would warrant examining the support within each interval before interpreting it as evidence for separate histories.
## Estimating species relationships
**guenomu** can estimate how support for the root changes when a published study treats descendants of an ancient duplication together or separately. A joint family tree retains the relationships across the duplication, as in the published comparison of multi-copy TreeFam families in twelve species of *Drosophila*. Separate trees give the two groups independent contributions to the model. We would compare the resulting distributions of species trees, keeping the two treatments separate because they use the same copies.

A second comparison concerns the persistent families alone and the wider set including shell and cloud families. In the PPanGGOLiN classification these partitions distinguish widespread families from those found in subsets of the population and those only rarely observed. The number of families containing the relevant taxa helps distinguish sparse coverage of a branch from conflict among trees.
### Comparing the signal of individual families
**genefam-dist** can compare the distances from alternative trees for the same family to a common set of reference species trees. Where the authors held the copies and evolutionary model fixed, differences between estimates from alternative alignments indicate sensitivity to alignment choice.

Each component tree of a PanMAN, called a PanMAT, supplies one topology for many blocks. Counting that topology once per block would give repeated weight to the same inference. To assess sensitivity to the choice of reference pangenome in Panmap, we could compare gene trees inferred separately for the same loci and samples under two alternative references. **genefam-dist** could identify the families whose distances to a common set of species trees changed most. With **guenomu** we could compare support for the same clades across the two collections of gene trees.

The [TreeSignal class](https://github.com/leomrtns/genefam-dist/blob/a49679cbc10c28843ddb285f3e58caa86466072b/python/treesignal/treesignal.py) makes the choice of scale explicit. The default divides distances by theoretical bounds. The software also distinguishes raw distances from a normalisation based on estimated probabilities. The [authors’ notes](https://github.com/leomrtns/genefam-dist/blob/a49679cbc10c28843ddb285f3e58caa86466072b/README.md) describe the extension of some distances to trees with several tips per species as experimental.

[Minh, Hahn and Lanfear (2020)](#ref-minh-2020) define the gene concordance factor for a branch relative to the trees that can resolve it. When comparing published IQ-TREE results for BUSCO markers and less widespread families, the same percentage can represent very different numbers of decisive trees. The treatment of extra copies also matters for comparisons with single-labelled trees.
## References
<a id="ref-deoliveiramartins-2008"></a>de Oliveira Martins, L., Leal, É. and Kishino, H. (2008). Phylogenetic Detection of Recombination with a Bayesian Prior on the Distance between Trees. *PLOS ONE 3, e2651*. [doi:10.1371/journal.pone.0002651](https://doi.org/10.1371/journal.pone.0002651)

<a id="ref-deoliveiramartins-2010"></a>de Oliveira Martins, L. and Kishino, H. (2010). Distribution of distances between topologies and its effect on detection of phylogenetic recombination. *Annals of the Institute of Statistical Mathematics 62, 145–159*. [doi:10.1007/s10463-009-0259-8](https://doi.org/10.1007/s10463-009-0259-8)

<a id="ref-deoliveiramartins-2015"></a>de Oliveira Martins, L., Mallo, D. and Posada, D. (2015). Phylogenetic Likelihood. *eLS, Wiley*. [doi:10.1002/9780470015902.a0005141](https://doi.org/10.1002/9780470015902.a0005141)

<a id="ref-deoliveiramartins-2016"></a>de Oliveira Martins, L., Mallo, D. and Posada, D. (2016). A Bayesian Supertree Model for Genome-Wide Species Tree Reconstruction. *Systematic Biology 65, 397–416*. [doi:10.1093/sysbio/syu082](https://doi.org/10.1093/sysbio/syu082) · [Study notes](https://github.com/leomrtns/guenomu/blob/033bd1c94db14ef17e547c5f4d2ddc9305e919ac/docs/papers/paper001_guenomu.md#empirical-benchmark)

<a id="ref-emms-2019"></a>Emms and Kelly (2019). OrthoFinder: phylogenetic orthology inference for comparative genomics. *Genome Biology 20, 238*. [doi:10.1186/s13059-019-1832-y](https://doi.org/10.1186/s13059-019-1832-y)

<a id="ref-katoh-2013"></a>Katoh and Standley (2013). MAFFT multiple sequence alignment software version 7: improvements in performance and usability. *Molecular Biology and Evolution 30, 772–780*. [doi:10.1093/molbev/mst010](https://doi.org/10.1093/molbev/mst010)

<a id="ref-minh-2020"></a>Minh, B. Q., Hahn, M. W. and Lanfear, R. (2020). New methods to calculate concordance factors for phylogenomic datasets. *Molecular Biology and Evolution 37, 2727–2733*. [doi:10.1093/molbev/msaa106](https://doi.org/10.1093/molbev/msaa106)

<a id="ref-minh-2020b"></a>Minh et al. (2020). IQ-TREE 2: new models and efficient methods for phylogenetic inference in the genomic era. *Molecular Biology and Evolution 37, 1530–1534*. [doi:10.1093/molbev/msaa015](https://doi.org/10.1093/molbev/msaa015)
