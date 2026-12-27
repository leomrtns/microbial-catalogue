# Pangenomes
Which genes occur in a species? Even a complete genome from one isolate may lack genes that are common in other members of the species. The *pangenome* of a collection of genomes comprises all the genetic material found in any of them.

By sampling additional isolates we may discover genes we had never seen in the species, even if we leave the original assemblies unchanged. We may also find that a gene family we thought was widespread occurs mainly in the one lineage we had sampled intensively.

Once we have identified the families in a pangenome, we can ask which occur together in the same genomes. To investigate how a particular stretch of DNA evolved we need more detail. For example, two isolates may have the same families but differ in the order of the genes along a chromosome. The distinction explains why researchers represent pangenomes in several different ways.
## Pangenomes and gene families
To record which families occur in each genome we can use a table with one row per family and one column per genome. If we also want to know which genes occur next to one another, we can draw a graph. To read a graph we need to know what each point, or *vertex*, represents. We also need to know why the authors joined two vertices with a line, or *edge*.

In one type of graph each vertex represents a gene family. In another it represents a segment of aligned sequence. By following a path through successive segments we can then read part or all of a particular genome.
### PanGBank and PPanGGOLiN
[Mainguy et al. (2026)](#ref-mainguy-2026) used PPanGGOLiN to compute the microbial pangenomes in [PanGBank](https://pangbank.genoscope.cns.fr/). Their [collections](https://github.com/labgem/PanGBank-cli/blob/de27e2efca274799d9da927dcd10d09f9525001d/README.md) include genomes from the Genome Taxonomy Database (GTDB) and a subset of the RefSeq reference sequences. Suppose we find a family in every RefSeq assembly of a species. If we include the other assemblies we may find isolates that lack the family. We therefore need to know which assemblies the authors included, particularly when many of the isolates came from a single study.

[Gautreau et al. (2020)](#ref-gautreau-2020) and [Arnoux et al. (2026)](#ref-arnoux-2026) describe the graphs used in [PPanGGOLiN](https://github.com/labgem/PPanGGOLiN/blob/339a4556f5c6955eda2a0e9f1f39235e7fa2d645/README.md). Each vertex represents a family. Two vertices are connected if members of the two families occur next to each other in at least one genome.

The authors classify families according to both the genomes in which they occur and the families that occur next to them. Broadly speaking, the *persistent* families are widespread. The *shell* families are common in subsets of the population, and the *cloud* families are rare.

In PanGBank we can look up the *exact core*, the *soft core* and the persistent families separately. To belong to the exact core, a family must occur in every genome. For the soft core, the authors require a family to be present in at least a specified fraction of the genomes. To identify persistent families, they also consider which genes are neighbours. We may find several copies of a family in a single genome under any of the three definitions.

We sometimes use *neighbourhood* in a different sense when comparing genomes. We may regard two genomes as neighbours because they contain the same set of families. Yet the genes in those genomes may occur in a different order or in different numbers.

In the [PPanGGOLiN documentation](https://github.com/labgem/PPanGGOLiN/blob/339a4556f5c6955eda2a0e9f1f39235e7fa2d645/docs/user/whatsNewInV2.md) the authors distinguish information about genomes, genes, families and graph edges. To compare sets of families we need a list of the families present in each genome. To compare gene order we also need the position of each copy.

You can submit queries to the public [PanGBank service](https://pangbank-api.genoscope.cns.fr/). In the [client documentation](https://github.com/labgem/PanGBank-api/blob/ca871c810a7c152a85e6bee3c48d1e85e8988baf/pangbank_api/sdk/README.md) the authors describe the summary tables and explain how to obtain individual or grouped files in HDF5 format. They deposited [data for their published example](https://zenodo.org/records/22081221) separately, as described in the [accompanying documentation](https://github.com/labgem/PanGBank-tutorial/blob/60a4fdb5e09d4460708ca07a7874e80c7adb7520/README.md). It remains unclear whether users can download the whole collection anonymously or redistribute it.

When a family occurs several times in one genome, we can count the family once, count every copy or count just the copies in excess of one. The [PanGBank authors](https://github.com/labgem/PanGBank-api/blob/ca871c810a7c152a85e6bee3c48d1e85e8988baf/pangbank_api/models.py#L69-L130) report separate totals for genes and families. If each prediction corresponds to an intact gene, subtracting the number of families from the number of genes gives the number of additional copies. Several predictions may instead be fragments of a single gene.
## Other representations
A difference in the number of families reported for the same genomes can arise during annotation or when researchers group the genes into families. In some graphs the units being compared are shorter or longer than a gene.

| Resource | What the authors represent | Implications for interpreting the data |
| --- | --- | --- |
| Panaroo ([Tonkin-Hill et al., 2020](#ref-tonkin-hill-2020)) | Groups of genes and their genomic context after correction for annotation and assembly errors | The [outputs](https://github.com/gtonkinhill/panaroo/blob/master/docs/gettingstarted/output.md) include a graph, a table of presence and absence, gene identifiers and alignments of core genes. If the authors correct an annotation in which a single gene was split in two, the family count can change. |
| panX ([Ding et al., 2018](#ref-ding-2018)) | An alignment and a tree for each family, alongside a separate tree for the strains | The [authors](https://github.com/neherlab/pan-genome-analysis) use phylogenetic information to split some groups of genes, for instance to separate copies related by duplication. Two groups with separate trees may belong to the same UniRef50 protein cluster. |
| PanGraph ([Noll et al., 2023](#ref-noll-2023)) | A path for each genome through blocks of homologous sequence. Within each block the sequences are aligned. | A block may end within a gene or span several genes. It may also occur more than once on a path. We can therefore obtain quite different counts for blocks and for gene copies. |
| PanGenome Graph Builder (PGGB) ([Garrison et al., 2024](#ref-garrison-2024)) | A path for each sequence through a graph derived from alignments | Where two paths share a segment, the authors propose that these parts of the sequences correspond. To judge the evidence for aligning a particular pair of positions, we need to examine the underlying sequences. |

![Three genomes and the paths they follow through shared PanGraph blocks](figures/pangraph-paths.png)

*Paths through shared sequence blocks.* The pink block occurs in genome C and the purple block in genome A. We can trace a route through the graph that passes through both blocks, although none of the three genomes contains both. [PanGraph glossary](https://github.com/neherlab/pangraph/blob/c6c3c5df61743b0cd725d2024db6c6d1828fbb5b/docs/docs/glossary.md), © 2022 Neher Lab, [MIT licence](https://github.com/neherlab/pangraph/blob/c6c3c5df61743b0cd725d2024db6c6d1828fbb5b/LICENSE), unchanged.

The developers of Panaroo, [PanGraph](https://github.com/neherlab/pangraph) and [PGGB](https://github.com/pangenome/pggb) distribute their software under the MIT licence. The panX authors provide source code and examples that you can browse online. The terms for reusing the examples in bulk remain unclear.
## PanMAN and Panmap
[Walia et al. (2026)](#ref-walia-2026) represented variation among genomes in a *pangenome mutation-annotated network* (PanMAN). For each tree in the network, called a *pangenome mutation-annotated tree* (PanMAT), the authors stored the sequence at the root. On each branch they recorded the substitutions, insertions, deletions and structural rearrangements they inferred. Connections between trees can represent recombination or horizontal gene transfer.

If thousands of descendants inherited the same change, we can record it just once on the ancestral branch. How much space might this save for a densely sampled species, such as one with many closely related isolates in AllTheBacteria?

As Walia and colleagues illustrate in their Figure 2, two copies of a block may have the same consensus sequence but occupy different positions in a PanMAT. Similarly, if two copies of a gene have identical sequences, we cannot tell from the sequence alone which position each copy occupied.

Using the authors’ program `panmanUtils`, we can export the sequences at the tips and the reconstructed ancestral sequences in FASTA format. We can also export a whole-genome alignment for each tree in Multiple Alignment Format (MAF), with a separate alignment for each block of sequences inferred to have a common origin.

Some assemblies consist of many separate stretches of sequence, called *contigs*. Walia and colleagues arranged the contigs according to the order of the corresponding sequences in a reference genome. They disregarded apparent deletions when these could be attributed to gaps in the assembly. As a result, two genes on opposite sides of a gap may appear to be neighbours purely because of the order in the reference.

For example, an annotation made with Bakta includes the identifier of the original contig, the start and end positions and the strand for each gene. With this information we can distinguish neighbours on the same contig from genes whose relative positions were inferred across a gap.

[Kramer et al. (2026, preprint)](#ref-kramer-2026) developed [Panmap](https://github.com/amkram/panmap/blob/1dbd2754e345a225386e7e54d15cdd8d3fd781a5/docs/index.md) to locate samples in an existing PanMAN. They compared short sequences of length *k*, called *k*-mers. In the Panmap index they recorded how the set of selected *k*-mers changed along each branch.

For an isolate, the closest reference for aligning reads and identifying variants can be a sampled genome or an inferred ancestor. For mixed samples, the authors assigned reads to nodes of the network. They estimated the relative abundance of each haplotype, a particular combination of genetic variants.

In an experiment with real sequencing reads, Kramer and colleagues withheld each test genome in turn. How many changes would be needed to place the genome at the node identified with Panmap? The authors compared this number, the *parsimony cost*, with the cost at the original position of the genome (their Figure 2).

The authors assigned a score of zero whenever the cost at the inferred position was equal to or lower than the original cost. Several placements could therefore receive the best score. Even if two isolates are placed at the same node, they may differ in the number of copies of a gene.

Walia and colleagues deposited the [PanMAN files on Zenodo](https://doi.org/10.5281/zenodo.17781629). Kramer and colleagues used several of these files for their benchmarks. The terms for reusing the deposited genomes remain unclear. The developers distribute the [PanMAN software](https://github.com/TurakhiaLab/PanMAN) under the [MIT licence](https://github.com/TurakhiaLab/PanMAN/blob/475d70bc608253bba3c86ef8d29a0947c56bb9ff/LICENSE) and [Panmap](https://github.com/amkram/panmap) under [GPLv3](https://github.com/amkram/panmap/blob/1dbd2754e345a225386e7e54d15cdd8d3fd781a5/LICENSE).
## Alignment and homology
In a family graph we join two families when we observe neighbouring genes. In a sequence graph we can represent a multiple alignment. By aligning two positions we propose that they descend from the same position in an ancestor, a hypothesis of *positional homology*. We may be able to recover every original sequence as a path through the graph even if we change which positions we align.

Consider two genomes in which two closely related copies of a gene lie side by side. We might find very few mismatches if we aligned the first copy in one genome with the second in the other. To interpret the resulting tree we need to know which copies descended from the same ancestral locus. Even when we agree on the pairing, we may still disagree on where to put gaps in the alignment of each pair.

The way we reconstruct ancestral sequences also affects file size. [Walia et al. (2026, p. 450)](#ref-walia-2026) report that their PanMAN files were 2.4 to 7 times as large when they reconstructed ancestors by likelihood as when they used Fitch parsimony. With Fitch parsimony we choose ancestral states that minimise the number of changes to encode for a given tree and alignment. We can thus obtain a smaller file without knowing whether the inferred ancestral sequences are a better account of the history of a particular gene.

[Wong, Suchard and Huelsenbeck (2008)](#ref-wong-2008) showed how uncertainty about the alignment can change phylogenetic conclusions. Consider two groups of researchers who inferred different trees for the same family. With the original alignments and a list of the copies that each group included, we can tell whether the researchers chose different loci or aligned the same sequences differently. If the authors combined the alignments of all the core genes and reported a single value for the support for a branch, we could not distinguish those effects from that value alone.
## References
<a id="ref-arnoux-2026"></a>Arnoux et al. (2026). [PPanGGOLiN software]. *Journal of Open Source Software, 11101*. [doi:10.21105/joss.11101](https://doi.org/10.21105/joss.11101)

<a id="ref-ding-2018"></a>Ding et al. (2018). panX: pan-genome analysis and exploration. *Nucleic Acids Research*. [doi:10.1093/nar/gkx977](https://doi.org/10.1093/nar/gkx977)

<a id="ref-garrison-2024"></a>Garrison et al. (2024). [Pangenome Graph Builder and variation graphs]. *Nature Methods*. [doi:10.1038/s41592-024-02430-3](https://doi.org/10.1038/s41592-024-02430-3)

<a id="ref-gautreau-2020"></a>Gautreau et al. (2020). PPanGGOLiN: depicting microbial diversity via a partitioned pangenome graph. *PLOS Computational Biology 16, e1007732*. [doi:10.1371/journal.pcbi.1007732](https://doi.org/10.1371/journal.pcbi.1007732)

<a id="ref-kramer-2026"></a>Kramer et al. (2026). [Panmap and placement in a pangenome mutation-annotated network]. *bioRxiv, preprint, version 2*. [Source](https://www.biorxiv.org/content/10.64898/2026.03.29.711974v2)

<a id="ref-mainguy-2026"></a>Mainguy et al. (2026). [PanGBank, a database of microbial pangenomes]. *Nucleic Acids Research*. [doi:10.1093/nar/gkag948](https://doi.org/10.1093/nar/gkag948)

<a id="ref-noll-2023"></a>Noll et al. (2023). PanGraph: scalable bacterial pan-genome graph construction. *Microbial Genomics 9, 001034*. [doi:10.1099/mgen.0.001034](https://doi.org/10.1099/mgen.0.001034)

<a id="ref-tonkin-hill-2020"></a>Tonkin-Hill et al. (2020). Producing polished prokaryotic pangenomes with the Panaroo pipeline. *Genome Biology 21, 180*. [doi:10.1186/s13059-020-02090-4](https://doi.org/10.1186/s13059-020-02090-4)

<a id="ref-walia-2026"></a>Walia et al. (2026). [PanMAN and the representation of pangenomes by mutation-annotated networks]. *Nature Genetics*. [doi:10.1038/s41588-025-02478-7](https://doi.org/10.1038/s41588-025-02478-7)

<a id="ref-wong-2008"></a>Wong, K. M., Suchard, M. A. and Huelsenbeck, J. P. (2008). Alignment uncertainty and genomic analysis. *Science 319, 473–476*. [doi:10.1126/science.1151532](https://doi.org/10.1126/science.1151532)
