# Phylogenomic inference
How can we infer the history of species from genes that may have different histories? In *phylogenomics* we compare evidence from many parts of the genome. We can estimate a tree for each gene family and ask which branches of the species tree we recover consistently. To interpret agreement or disagreement among those trees, we first need to know which comparisons were possible.

For example, suppose one group of researchers placed species A and B together in a gene tree. A second group, studying a different gene, placed A next to C. If the second group never sampled B, we cannot use their tree to test the proposed relationship between A and B. We have no reason yet to conclude that the genes have different histories.
## From loci to trees
Each tip of a gene tree represents a sequence. Often we also need to know which copy of the gene was sequenced. Suppose a gene was duplicated and only one of the resulting copies, or *paralogues*, lies in a region we want to study. If the copies have identical sequences and we record only the sequence identifier, we cannot tell which copy a tip represents.

The position of each copy matters because genes that lie close together on a chromosome can be inherited or transferred together. We might then infer the same history for several genes because of a single event.

For each published tree we need to know which species each tip belongs to, which edition of the family classification the authors used and how they aligned the sequences. We may infer different trees from the same sequences if we align them differently. If we change the definition of the family, we may even change which sequences we include.
### What the software estimates
When we align sequences, we propose that the positions in each column correspond to one another. A multiple alignment obtained with MAFFT ([Katoh and Standley, 2013](#ref-katoh-2013)) is one such proposal. If we then use IQ-TREE ([Minh et al., 2020](#ref-minh-2020b)) to estimate a tree, the relationships we infer depend on both the alignment and the model of sequence evolution. With one alignment we may find strong support for a division of the sequences into two groups. With another equally plausible alignment we may no longer recover that division.

We can also ask which branches in the history of a gene family arose by duplication and which by speciation. [Emms and Kelly (2019)](#ref-emms-2019) explain how they compared gene trees with a species tree in OrthoFinder to infer duplications and identify orthologues, genes whose lineages separated at speciation. If we used a species tree to assign the genes to groups of orthologues, we would expect some agreement between the groups and that tree. Such agreement would have limited value as independent evidence for the species tree.

If two published trees for a family differ, we could start by asking whether the authors included the same copies. If the difference persists when we compare the same copies, we can examine the alignments and the assumptions each group made about sequence evolution. For this we need the alignments as well as the estimated trees. We could answer none of these questions from the family names alone.
### Likelihood and the unobserved ancestors
Consider a single column in an alignment of DNA sequences. We usually know which nucleotide occurs at each tip of the tree. We rarely know which nucleotide was present at any of the ancestral nodes. Many combinations of ancestral states could account for what we observe at the tips.

To calculate the likelihood of the observations for a given tree, we sum over all these possibilities. The weight we assign to each depends on the lengths of the branches and on our model of how sequences change. If we chose only the most plausible ancestral sequence at each node, we would ignore the contributions of the other possibilities.

[de Oliveira Martins, Mallo and Posada (2015)](#ref-deoliveiramartins-2015) explain how to do this calculation by *pruning*. Consider the descendants of one internal node. For each possible nucleotide at that node, we calculate the probability of the observations among its descendants. We can then use these conditional probabilities in the calculation for the rest of the tree without considering every combination of states in that subtree again.

In this way we can compare trees even when we have many unobserved ancestors. The likelihood still depends on which positions we put in the same column of the alignment.
## Identity across the chosen families
Two isolates may be indistinguishable for a given set of gene families. What would justify using a single representative in a phylogeny? For each family we can ask whether the two genomes contain the same sequences and whether each sequence occurs equally often in both genomes. Only if both conditions hold for every family are the genomes identical across the families under study.

The choice between comparing coding DNA and comparing proteins depends on the question. Two coding sequences can differ at a nucleotide yet encode the same amino acid at that position. Such *synonymous substitutions* distinguish genomes that we might otherwise group together on the basis of their proteins.

Sometimes we cannot assign a gene to a family with confidence. In that case the assignment remains unresolved. We would need separate evidence to conclude that the family was absent.

It is possible to give identical sequences the same identifier and still record the position of every copy in its original assembly. Likewise, even when two isolates have identical sequences, the dates and places of collection may differ. If accounts of a sample conflict, we need to know the source of each account.

Two isolates can even have the same position in a tree without having identical sequences. Researchers use Panmap to place sequencing reads on a pangenome mutation-annotated network (PanMAN), a set of connected trees representing variation among genomes. To interpret a placement we need to identify the sample, the reference network and the node chosen. That node may represent a sampled genome or a reconstructed ancestor.
### Comparing classifications of the same loci
Suppose we compare family assignments in PanGBank, a collection of microbial pangenomes, with those published by another group for the same assemblies. We might find different numbers of families with multiple copies in the same assembly. Before attributing this difference to the definition of the families, we would need to check whether a gene annotated as a single locus in one collection had been split into fragments in the other.

Even for the same loci we may disagree on how to define a family. Consider two copies that arose by duplication in a distant ancestor. In the OMA orthology database we may find the two copies in separate groups if we choose a reference ancestor in which both copies were already present. On the basis of sequence similarity we might find them both in one UniRef50 cluster. With both assignments for each locus we can examine how much our interpretation depends on the classification.
## Linked gene histories
How much do we learn about the relationships among species from a single family? We could select a set of reference trees and use **genefam-dist** to measure the distance from the published tree for each family to each reference in turn.

To consider the families together, we could use **guenomu** ([de Oliveira Martins et al., 2016](#ref-deoliveiramartins-2016)) to estimate a probability distribution over species trees. For this we would use the gene trees and a record of which species each gene copy came from.

Consider a biosynthetic cluster, a group of neighbouring genes involved in the production of a compound. The genes may have been inherited or transferred together. If we infer similar trees for these genes, we may be seeing the consequences of a single event.
### A proposed comparison of linked and dispersed genes
How often would we infer the same branching pattern, or *topology*, from different genes in the cluster? Using **genefam-dist**, we could compare each gene tree with the same set of candidate species trees and identify the closest match. We could then ask whether we find the same match more often for genes from the same cluster than for genes scattered across the genome.

The probability we assign to a topology after taking account of the gene trees is its *posterior probability*. We could omit the whole cluster and use **guenomu** to estimate how much that probability changed. For comparison, we could omit the same number of families from dispersed loci. We would choose families as similar as possible in the taxa sampled, the number of copies and the degree to which the gene trees were resolved.

In both comparisons we would need to know which copies the original authors included in each tree. This is particularly important when only one of several paralogues belongs to the cluster.
### Can a single gene have several histories?
When we estimate one tree for a whole gene, we consider all the positions in the gene together. After recombination, however, different parts of the gene may have different histories. We can also infer different trees from two short stretches of sequence simply because very few positions differ in a way that distinguishes the alternatives. How much weight should we give a change in the preferred tree?

[de Oliveira Martins, Leal and Kishino (2008)](#ref-deoliveiramartins-2008) considered trees for neighbouring stretches of sequence. In their model, the probability assigned to a pair of trees before examining the sequence data depends on the distance between the two topologies. This is the *prior probability*. For a given tree there may be many more trees at one distance than at another. As [de Oliveira Martins and Kishino (2010)](#ref-deoliveiramartins-2010) explain, we need to specify whether we assign a probability to each individual tree or to all the trees at a given distance taken together.

For published trees from different parts of the same gene, we could use genefam-dist to ask whether the disagreements concern the same relationships among species throughout the gene. If the preferred relationship changed, we would first examine the support for it in each part of the gene. With little support in either part, we might have no reason to infer separate histories.
## Estimating species relationships
Would we infer a different root for the species tree if we divided a family into two groups at an ancient duplication? If we estimate a single tree for the whole family, we retain information about the relationships between the two groups. For example, de Oliveira Martins and colleagues retained these relationships in their comparison of TreeFam families with multiple copies in twelve species of *Drosophila*. If we estimate a tree for each group separately and treat them as independent, we no longer use those relationships.

We could use **guenomu** to compare the resulting distributions of species trees, paying particular attention to the probability of each possible root. Because we would use the same copies in both analyses, we would report the two estimates separately.
### Which families are informative about a branch?
How much do the relationships we infer depend on including less widespread families? In the PPanGGOLiN classification, *persistent* families are generally widespread, *shell* families occur in subsets of the population and *cloud* families are rare. We could compare the persistent families alone with all three groups together. For each branch we would count how many families include the taxa needed to distinguish the alternatives. If support for the branch were weak, we could then ask whether we had few relevant trees to compare or many trees that disagreed.
### Comparing the signal of individual families
Consider two published trees for the same family, estimated from different alignments of the same copies under the same model of sequence evolution. With **genefam-dist** we could compare both trees with the same set of reference species trees. A difference in the distances to a reference would indicate how sensitive that comparison was to the choice of alignment.

In a PanMAN, many blocks of sequence are represented by a single tree called a PanMAT. If we counted this topology once for each block, we would count the same inference many times.

Does the choice of reference pangenome in Panmap affect the relationships we infer? Suppose we had two sets of gene trees for the same samples and loci, each inferred using a different reference. With **genefam-dist** we could identify the families for which the distances to a common set of species trees changed most. We could then use **guenomu** to compare support for the same clades across the two sets of gene trees. A *clade* comprises an ancestor and all its descendants.

When comparing distances we need to specify the scale. In the [TreeSignal class](https://github.com/leomrtns/genefam-dist/blob/a49679cbc10c28843ddb285f3e58caa86466072b/python/treesignal/treesignal.py) of genefam-dist, the default is to divide each distance by its theoretical bound. We can also use the original distances or normalise them using estimated probabilities. In the [notes on genefam-dist](https://github.com/leomrtns/genefam-dist/blob/a49679cbc10c28843ddb285f3e58caa86466072b/README.md) the developers caution that for some distances the extension to trees with several tips per species is experimental.

[Minh, Hahn and Lanfear (2020)](#ref-minh-2020) define the *gene concordance factor* for a branch as the percentage of decisive gene trees in which we recover that branch. A tree is decisive if it contains the taxa needed to distinguish the alternatives at that branch.

Consider two studies in which the authors used IQ-TREE. In one study they chose a BUSCO reference set of widespread markers that usually occur in a single copy. In the other they studied rarer families. Even if the authors reported identical percentages, the number of decisive trees in the two studies might differ greatly. When we compare their results with those for trees in which each species occurs only once, we also need to know how the authors treated additional copies.
## References
<a id="ref-deoliveiramartins-2008"></a>de Oliveira Martins, L., Leal, É. and Kishino, H. (2008). Phylogenetic Detection of Recombination with a Bayesian Prior on the Distance between Trees. *PLOS ONE 3, e2651*. [doi:10.1371/journal.pone.0002651](https://doi.org/10.1371/journal.pone.0002651)

<a id="ref-deoliveiramartins-2010"></a>de Oliveira Martins, L. and Kishino, H. (2010). Distribution of distances between topologies and its effect on detection of phylogenetic recombination. *Annals of the Institute of Statistical Mathematics 62, 145–159*. [doi:10.1007/s10463-009-0259-8](https://doi.org/10.1007/s10463-009-0259-8)

<a id="ref-deoliveiramartins-2015"></a>de Oliveira Martins, L., Mallo, D. and Posada, D. (2015). Phylogenetic Likelihood. *eLS, Wiley*. [doi:10.1002/9780470015902.a0005141](https://doi.org/10.1002/9780470015902.a0005141)

<a id="ref-deoliveiramartins-2016"></a>de Oliveira Martins, L., Mallo, D. and Posada, D. (2016). A Bayesian Supertree Model for Genome-Wide Species Tree Reconstruction. *Systematic Biology 65, 397–416*. [doi:10.1093/sysbio/syu082](https://doi.org/10.1093/sysbio/syu082) · [Study notes](https://github.com/leomrtns/guenomu/blob/033bd1c94db14ef17e547c5f4d2ddc9305e919ac/docs/papers/paper001_guenomu.md#empirical-benchmark)

<a id="ref-emms-2019"></a>Emms and Kelly (2019). OrthoFinder: phylogenetic orthology inference for comparative genomics. *Genome Biology 20, 238*. [doi:10.1186/s13059-019-1832-y](https://doi.org/10.1186/s13059-019-1832-y)

<a id="ref-katoh-2013"></a>Katoh and Standley (2013). MAFFT multiple sequence alignment software version 7: improvements in performance and usability. *Molecular Biology and Evolution 30, 772–780*. [doi:10.1093/molbev/mst010](https://doi.org/10.1093/molbev/mst010)

<a id="ref-minh-2020"></a>Minh, B. Q., Hahn, M. W. and Lanfear, R. (2020). New methods to calculate concordance factors for phylogenomic datasets. *Molecular Biology and Evolution 37, 2727–2733*. [doi:10.1093/molbev/msaa106](https://doi.org/10.1093/molbev/msaa106)

<a id="ref-minh-2020b"></a>Minh et al. (2020). IQ-TREE 2: new models and efficient methods for phylogenetic inference in the genomic era. *Molecular Biology and Evolution 37, 1530–1534*. [doi:10.1093/molbev/msaa015](https://doi.org/10.1093/molbev/msaa015)
