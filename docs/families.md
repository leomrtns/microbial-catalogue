# Pangenomes, protein families and orthology
A family present twice on one chromosome and once on another contributes one presence to each genome in a binary matrix. A table of counts preserves the difference in copy number. To establish whether the two loci on the first chromosome encode the same protein, we also need a sequence identifier for each occurrence.
## UniRef, UniProtKB and UniParc
The [UniProt Consortium (2025)](https://doi.org/10.1093/nar/gkae1010) maintains [UniProtKB](https://www.uniprot.org/uniprotkb/) for annotated protein records, [UniParc](https://www.uniprot.org/uniparc/) for distinct amino acid sequences and [UniRef](https://www.uniprot.org/uniref/) for clusters of similar sequences. The [bulk downloads](https://www.uniprot.org/help/downloads) include UniRef representatives in FASTA and cluster membership in XML, with [RDF distributions](https://github.com/awslabs/open-data-registry/blob/9e80aa3440d30163bb45dbfe3c39042e8eb22fdc/datasets/uniprot.yaml) also available. UniProt data are available under [CC BY 4.0](https://www.uniprot.org/help/license).

[Suzek et al. (2015)](https://doi.org/10.1093/bioinformatics/btu739) describe two details that affect our definition of identity. UniRef100 groups identical sequences together with certain shorter fragments. For UniRef50 the authors apply identity and overlap criteria relative to a seed. Two members can therefore share less than 50% identity with each other. When comparing family assignments from several sources, we would keep the UniRef release used by each, since a change of representative can change the cluster name.
## What Bakta records
[Schwengers et al. (2021)](https://doi.org/10.1099/mgen.0.000685) describe Bakta, which the AllTheBacteria team used to annotate the assemblies of interest. The [Bakta database](https://github.com/oschwengers/bakta#database) distinguishes identical proteins from progressively broader groups. PSC denotes clusters associated with UniRef90 and PSCC denotes clusters of clusters associated with UniRef50. The [full and light databases](https://doi.org/10.5281/zenodo.14916843) differ in the detail they provide. Redistribution terms for the combined annotations remain unconfirmed.

Bakta can assign a cluster by similarity. For each locus we would keep the reported assignment alongside the family we choose for the catalogue. A missing UniRef50 reference leaves the assignment unresolved. The fields retained in the compact ATB export still need checking against the original annotations.
## Pangenomes and gene families
### PanGBank and PPanGGOLiN
[Mainguy et al. (2026)](https://doi.org/10.1093/nar/gkag948) computed the microbial pangenomes in [PanGBank](https://pangbank.genoscope.cns.fr/) with PPanGGOLiN. Their [collections](https://github.com/labgem/PanGBank-cli/blob/de27e2efca274799d9da927dcd10d09f9525001d/README.md) include GTDB genomes and a RefSeq subset. A family present in every RefSeq assembly of a species may occur less consistently across the wider collection. The identity of the assemblies in each comparison matters particularly for species with many isolates from a single study.

[Gautreau et al. (2020)](https://doi.org/10.1371/journal.pcbi.1007732) and [Arnoux et al. (2026)](https://doi.org/10.21105/joss.11101) describe [PPanGGOLiN](https://github.com/labgem/PPanGGOLiN/blob/339a4556f5c6955eda2a0e9f1f39235e7fa2d645/README.md). A vertex represents a family and an edge records adjacency between members of two families in at least one genome. The authors use both the distribution of families among genomes and their genomic neighbourhoods to estimate which families belong to the persistent, shell and cloud partitions. Broadly, these comprise widespread families, families shared by subsets of the population and rare families, respectively.

PanGBank reports the exact core, the soft core and the persistent partition separately. A family belongs to the exact core if it occurs in every genome. A soft core admits some absences according to a frequency threshold. The persistent partition also takes account of neighbouring families. Any of these sets can include families with multiple copies.

We use *neighbourhood* in a different sense when selecting genomes that contain the same set of families. Those genomes may differ in gene order and copy number. The [PPanGGOLiN documentation](https://github.com/labgem/PPanGGOLiN/blob/339a4556f5c6955eda2a0e9f1f39235e7fa2d645/docs/user/whatsNewInV2.md) distinguishes attributes of genomes, genes, families and graph edges. A comparison of family sets needs the membership of each genome. A comparison of gene order also needs the positions of individual copies.

The [PanGBank service](https://pangbank-api.genoscope.cns.fr/) and [client documentation](https://github.com/labgem/PanGBank-api/blob/ca871c810a7c152a85e6bee3c48d1e85e8988baf/pangbank_api/sdk/README.md) describe public queries, tabular summaries and individual or grouped HDF5 files. The authors deposited [data for their published example](https://zenodo.org/records/22081221) separately, as described in the [accompanying documentation](https://github.com/labgem/PanGBank-tutorial/blob/60a4fdb5e09d4460708ca07a7874e80c7adb7520/README.md). Anonymous bulk access and permission to redistribute the full collection remain unconfirmed.
### What PanGBank counts
The [PanGBank authors](https://github.com/labgem/PanGBank-api/blob/ca871c810a7c152a85e6bee3c48d1e85e8988baf/pangbank_api/models.py#L69-L130) record a genome’s contribution to each pangenome separately. A family with five copies in that genome contributes five genes, one family and one family in multiple copies. A split gene can also produce several predictions, so the authors report fragments separately.

The Python example checks which totals PanGBank records by partition. The variable `model_url` points to the public file defining the tables. Python’s `ast` module reads the declarations without running the downloaded code. The class `GenomeInPangenomeMetric` describes one genome in one pangenome. The loop prints the measurements available for each partition.

```python
import ast
from urllib.request import urlopen

# Read the authors’ definition of the summary fields as text.
model_url = (
    "https://raw.githubusercontent.com/labgem/PanGBank-api/"
    "ca871c810a7c152a85e6bee3c48d1e85e8988baf/pangbank_api/models.py"
)
with urlopen(model_url, timeout=30) as response:
    definitions = ast.parse(response.read())

# Find the record describing a genome’s contribution to one pangenome.
classes = {c.name: c for c in definitions.body if isinstance(c, ast.ClassDef)}
record = classes["GenomeInPangenomeMetric"]
fields = [f.target.id for f in record.body if isinstance(f, ast.AnnAssign)]

# Remove the partition prefix to make the lists comparable.
for group in ("exact_core", "soft_core", "persistent", "shell", "cloud"):
    prefix = group + "_"
    print(group, [name[len(prefix):] for name in fields if name.startswith(prefix)])
```

For both cores the output lists counts of genes and families. For the persistent, shell and cloud partitions it also lists fragmented genes, families containing fragments and families in multiple copies. Subtracting the number of core families from the number of core genes gives the number of additional predictions in that genome. These predictions could all belong to one family or be distributed among several.

PanGBank can also [retain the source of each metadata value](https://github.com/labgem/PanGBank-api/blob/ca871c810a7c152a85e6bee3c48d1e85e8988baf/pangbank_api/models.py#L484-L517). This arrangement would let us keep different descriptions of the same specimen even when its gene complement is identical to that of another isolate.
### Other representations
| Resource | Observations represented | Consequence for this catalogue |
| --- | --- | --- |
| [Panaroo](https://doi.org/10.1186/s13059-020-02090-4) | Gene clusters and their genomic context, with corrections for annotation and assembly errors | The [output descriptions](https://github.com/gtonkinhill/panaroo/blob/master/docs/gettingstarted/output.md) distinguish the graph, a binary matrix, gene identifiers and core alignments. A disagreement in family counts can arise during correction of a split gene. |
| [panX](https://doi.org/10.1093/nar/gkx977) | Families accompanied by alignments and trees, with a separate strain phylogeny | The [authors](https://github.com/neherlab/pan-genome-analysis) describe splitting clusters using phylogenetic information, including some paralogues. Two trees for two resulting groups can describe different parts of what UniRef50 treats as one family. |
| [PanGraph](https://doi.org/10.1099/mgen.0.001034) | Genomes as paths through blocks of homologous sequence, with alignments within blocks | A block can end within a gene, span several genes or recur on a path. The number of blocks and the number of gene copies can therefore differ. |
| [PanGenome Graph Builder (PGGB)](https://doi.org/10.1038/s41592-024-02430-3) | Sequences as paths through a graph derived from alignments | A shared segment expresses a proposed correspondence between sequences. Assessing the support for an aligned site requires the underlying sequence comparison. |

![Three genomes and the paths they follow through shared PanGraph blocks](figures/pangraph-paths.png)

*Paths through shared sequence blocks.* The pink block occurs in C and the purple block in A. A walk through the graph can include both, although none of the three genomes does. [PanGraph glossary](https://github.com/neherlab/pangraph/blob/c6c3c5df61743b0cd725d2024db6c6d1828fbb5b/docs/docs/glossary.md), © 2022 Neher Lab, [MIT licence](sources.md#upstream-licences), unchanged.

Panaroo, [PanGraph](https://github.com/neherlab/pangraph) and [PGGB](https://github.com/pangenome/pggb) distribute their software under the MIT licence. The panX authors provide source code and browsable examples. Bulk reuse terms for the examples remain unclear.
### PanMAN and Panmap
In the *pangenome mutation-annotated network* (PanMAN) of [Walia et al. (2026)](https://doi.org/10.1038/s41588-025-02478-7), each component tree (PanMAT) stores a root sequence. Its branches record inferred substitutions, insertions, deletions and structural rearrangements. Edges between trees can represent recombination or horizontal gene transfer. A single annotation on an ancestral branch can describe a change shared by thousands of descendants. This form of compression is of particular interest for the densely sampled species in [AllTheBacteria](genomes.md#comparing-miniphy-and-panman).

Duplicated blocks can share a consensus sequence while occupying distinct positions in a PanMAT (Fig. 2). The authors’ utility, `panmanUtils`, can export the sequences at the tips and the reconstructed ancestral sequences in FASTA format. It can also export a whole-genome alignment for each tree in MAF format, with one alignment block per inferred homologous block. For a family with two identical copies, the sequence alone leaves their positions ambiguous.

For fragmented assemblies, Walia and colleagues describe how a reference genome guides the ordering of contigs. They remove apparent deletions attributable to assembly gaps. Two genes on opposite sides of such a gap may appear adjacent because of the reference order. We would retain the original contig, interval and strand for each Bakta prediction and distinguish neighbours on the same contig from those inferred across a gap.

[Kramer et al. (2026, preprint)](https://www.biorxiv.org/content/10.64898/2026.03.29.711974v2) developed [Panmap](https://github.com/amkram/panmap/blob/1dbd2754e345a225386e7e54d15cdd8d3fd781a5/docs/index.md) to place samples in an existing PanMAN. The Panmap index records how the set of short sequences (*k*-mers) selected for comparison changes along each branch. For a single isolate, the closest reference for read alignment and variant calling can be a sampled genome or an inferred ancestor. For [mixed samples](metagenomes.md#applications-to-this-catalogue-and-phylogenomics), Panmap assigns reads to nodes and estimates haplotype abundances.

In the placement experiment with real reads, the authors withheld each test genome in turn. They compared the parsimony cost at the node chosen by Panmap with the cost at the genome’s original position (Fig. 2). An equal or lower cost scored zero. Several distinct placements can therefore receive the best score. Two isolates placed at the same node can still differ in gene copy number.

Walia and colleagues deposited the [PanMAN files on Zenodo](https://doi.org/10.5281/zenodo.17781629). Kramer and colleagues used several of these files for their benchmarks. Reuse terms for the deposited genomes remain unverified here. The authors distribute the [PanMAN software](https://github.com/TurakhiaLab/PanMAN) under the [MIT licence](https://github.com/TurakhiaLab/PanMAN/blob/475d70bc608253bba3c86ef8d29a0947c56bb9ff/LICENSE) and [Panmap](https://github.com/amkram/panmap) under [GPLv3](https://github.com/amkram/panmap/blob/1dbd2754e345a225386e7e54d15cdd8d3fd781a5/LICENSE).
### Alignment and homology
An edge in a family graph records adjacency. A sequence graph can encode a multiple alignment, which is a hypothesis about homology. Several incompatible alignments may preserve all the original sequences as paths.

Consider two genomes with closely related tandem copies. An alignment may pair the first copy in one genome with the second in the other and still have few mismatches. The phylogenetic interpretation depends on which copies descend from the same ancestral locus. Even with the copies correctly paired, the position of gaps within each copy may remain uncertain.

The choice of ancestral reconstruction also affects compression. [Walia et al. (2026, p. 450)](https://doi.org/10.1038/s41588-025-02478-7) report that their likelihood-based PanMAN files were 2.4 to 7 times as large as those obtained with Fitch parsimony (p. 450). For a given tree and alignment, parsimony minimises the number of changes to encode. A smaller file consequently gives little indication of how well the inferred ancestors represent the history of a particular gene.

[Wong, Suchard and Huelsenbeck (2008)](https://doi.org/10.1126/science.1151532) showed how alignment uncertainty can change phylogenetic conclusions. Retaining each family’s alignment and the copies used in its tree lets us distinguish uncertainty about positional homology from disagreement about the loci included. A single support value from a concatenated core alignment obscures both effects.
## Biosynthetic gene clusters
A gene family groups homologous sequences wherever they occur. A biosynthetic gene cluster (BGC) comprises neighbouring genes that contribute to the production of a metabolite. These genes can belong to several unrelated families. A gene cluster family (GCF) groups similar clusters within or across genomes.

Suppose two isolates agree in sequence and copy number across all the families of interest. In one isolate, one of two identical copies lies in a predicted biosynthetic region. In the other, both copies lie elsewhere. A comparison of family content groups the isolates together, whereas a comparison of physical neighbourhoods distinguishes them. A link from the region to the protein sequence alone would assign both copies in the first isolate to the region. We need the identity of the individual locus.
### Predicted regions and curated clusters
The [antiSMASH database](https://antismash-db.secondarymetabolites.org/) provides precomputed predictions for microbial genomes ([Blin et al., 2026](https://doi.org/10.1093/nar/gkaf1210)). [IMG-ABC](https://doi.org/10.1093/nar/gkz932) places predictions and experimentally characterised clusters alongside the genomes in IMG. For assemblies shared with [ATB](genomes.md#gecco-predictions), the boundaries reported by different sources may disagree even when they describe the same neighbourhood. A region that reaches a contig end may represent only part of a cluster. Two fragments from a single cluster could then count as two predictions.

For each locus we would record physical overlap with a predicted interval separately from evidence for a biosynthetic role. [MIBiG](specialist.md#mibig-and-compound-activity) curators link particular clusters to products reported in the literature. Whether another isolate carrying a similar region produces the same compound remains an open question.
### Gene cluster families
[BiG-FAM](https://bigfam.bioinformatics.nl/) groups predicted regions from isolate genomes and metagenome-assembled genomes using BiG-SLiCE ([Kautsar et al., 2021](https://doi.org/10.1093/nar/gkaa812)). The authors of [BiG-SLiCE](https://doi.org/10.1093/gigascience/giaa154) compared the protein domain composition of more than a million clusters. [Navarro-Muñoz et al. (2020)](https://doi.org/10.1038/s41589-019-0400-9) used BiG-SCAPE to represent similarities among clusters as a network and CORASON to examine evolutionary relationships within groups. The network and the constituent gene trees describe different relationships.

Two regions may share many domains yet differ in the order of their genes. Their grouping depends on the weight given to those differences and on where the authors draw family boundaries. For classifications made with [BiG-SCAPE 2.0 or BiG-SLiCE 2.0](https://doi.org/10.1038/s41467-026-68733-5) we would keep each GCF identifier with the collection, method and grouping criterion that defined it. Two classifications of one region still describe one observation. Bulk access and reuse terms for the antiSMASH database, IMG-ABC and BiG-FAM remain unverified here.
## OMA
[OMA](https://omabrowser.org/oma/about/) describes relationships between genes in a collection of reference proteomes. Its authors distinguish pairwise predictions of orthology, groups of mutually orthologous genes and hierarchical orthologous groups. [Altenhoff et al. (2021)](https://doi.org/10.1093/nar/gkaa1007) describe the database and its interfaces.

Each hierarchical group refers to the descendants of a gene in an ancestral species. A duplication after that ancestor can give rise to several members in the same present-day genome. If we move the reference point towards the tips of the species tree, those copies may fall into separate groups. A count of families defined in this way depends on the ancestral level at which we count them.

The [OMA Browser](https://omabrowser.org/oma/) offers flat files in bulk as well as programmatic access. The [terms of use](https://omabrowser.org/oma/terms_of_use/) specify CC BY 4.0 for data unless otherwise stated.
## eggNOG
[Hernández-Plaza et al. (2026)](https://doi.org/10.1093/nar/gkaf1249) describe eggNOG v7, a collection of orthologous groups at multiple taxonomic levels with functional annotations. The [companion software documentation](https://github.com/eggnogdb/eggnog-mapper) describes roughly 59 million proteins and a core download of about 45 GB for version 3 of eggNOG-mapper. The [core reference files](https://data.cgmlab.org/eggnog-mapper/) are available in bulk. Redistribution terms for the combined functional classifications remain unconfirmed.
## BUSCO and OrthoDB
[Simão et al. (2015)](https://doi.org/10.1093/bioinformatics/btv351) proposed assessing completeness with genes that are usually present in a single copy in a given lineage. [Tegenfeldt et al. (2025)](https://doi.org/10.1093/nar/gkae987) describe the relationship between BUSCO and OrthoDB. OrthoDB covers a wider range of orthologous groups. The [BUSCO reference sets](https://busco.ezlab.org/busco_userguide.html) draw on a deliberate selection from these groups.

BUSCO distributes the lineage sets as public archives. We could not verify redistribution rights for all lineage sets. A high BUSCO completeness estimate indicates good recovery of the expected markers. Gene families selected for their usual occurrence in one copy would give a biased picture of duplication across the genome.
## PhylomeDB
[Fuentes et al. (2022)](https://doi.org/10.1093/nar/gkab966) describe [PhylomeDB](https://phylomedb.org/), which provides gene trees and alignments centred on the genes of particular genomes. Trees centred on different genes can share many of the same sequences. [FAIRsharing](https://fairsharing.org/FAIRsharing.7hxxc4), as recorded in [Bioregistry](https://bioregistry.io/phylomedb), lists the downloads under [CC BY-NC-SA 2.0](https://creativecommons.org/licenses/by-nc-sa/2.0/). We therefore exclude them from the catalogue.
## Published comparisons
In their [empirical comparison](https://github.com/leomrtns/guenomu/blob/033bd1c94db14ef17e547c5f4d2ddc9305e919ac/docs/papers/paper001_guenomu.md#empirical-benchmark), de Oliveira Martins, Mallo and Posada used [TreeFam](https://doi.org/10.1093/nar/gkt1055) families represented in at least four of twelve *Drosophila* species. Of 2,562 families with paralogues, they selected the 43 largest, with 102 to 295 tips per tree. These families supported the accepted root without an outgroup. The 4,591 single-copy families recovered the unrooted topology from the original maximum likelihood trees. The deliberate selection of large families matters when interpreting the difference.

[De Oliveira Martins and Dessimoz (2018)](https://github.com/leomrtns/genefam-dist/blob/a49679cbc10c28843ddb285f3e58caa86466072b/docs/Evolution2018_LeoMartinsPoster.pdf) compared fungal families from OMA with a fixed set of reference trees. A gene tree can be closest to one reference in terms of shared splits and to another in terms of the duplications required to reconcile their histories.
## Applications to the catalogue and phylogenomics
### Identity across the chosen families
For the catalogue, two genomes agree across the selected families when the sequences within each family agree, including the number of copies of each sequence. Whether to compare coding DNA or translated proteins remains a scientific choice. Synonymous substitutions distinguish some genomes that would share an entry at the protein level. An unresolved assignment also needs to remain distinguishable from an observed absence.

Loci with identical sequences could share a sequence identifier in the catalogue. Each occurrence would still point to its original position in an assembly. We would keep the collection date and locality for every sample, including conflicting reports and their sources. A separate record for each Panmap placement would link the sample to the reference PanMAN and identify the chosen node as a sampled genome or an inferred ancestor.

Among assemblies shared with PanGBank we can compare how many families occur in multiple copies on a common set of loci. A discrepancy may reflect fragmentation of a gene or a difference in family definition. An ancient duplication, for instance, may leave two groups at a recent ancestral level in OMA while all copies belong to one UniRef50 cluster. Keeping both assignments for each locus preserves the evidence for either interpretation.
### Linked gene histories
Genes in a [biosynthetic cluster](families.md#biosynthetic-gene-clusters) may share a history of inheritance or transfer. Agreement among their published gene trees could then reflect a single event. With **genefam-dist** we could measure the distances of these trees to the same candidate species trees. We could then assess how often linked families favour the same alternative topology compared with families at dispersed loci.

With **guenomu** we could measure how posterior support for that topology changes when we omit the whole neighbourhood. For comparison we could omit the same number of dispersed families, matched as closely as possible for taxon coverage, copy number and tree resolution. Both comparisons require a record of which copies entered each tree, particularly when only one paralogue belongs to the cluster.
### Estimating species relationships
**guenomu** can estimate how support for the root changes when a published study treats descendants of an ancient duplication together or separately. A joint family tree retains the relationships across the duplication, as in the TreeFam comparison. Separate trees give the two groups independent contributions to the model. We would compare the resulting distributions of species trees, keeping the two treatments separate because they use the same copies.

A second comparison concerns the persistent families alone and the wider set including shell and cloud families. The number of families containing the relevant taxa helps distinguish sparse coverage of a branch from conflict among trees.
### Comparing the signal of individual families
**genefam-dist** can compare the distances from alternative trees for the same family to a common set of reference species trees. Where the authors held the copies and evolutionary model fixed, differences between estimates from alternative alignments indicate sensitivity to alignment choice.

A PanMAT supplies one topology for many blocks. Counting that topology once per block would give repeated weight to the same inference. To assess sensitivity to the choice of reference pangenome in Panmap, we could compare gene trees inferred separately for the same loci and samples under two alternative references. **genefam-dist** could identify the families whose distances to a common set of species trees changed most. With **guenomu** we could compare support for the same clades across the two collections of gene trees.

The [TreeSignal class](https://github.com/leomrtns/genefam-dist/blob/a49679cbc10c28843ddb285f3e58caa86466072b/python/treesignal/treesignal.py) makes the choice of scale explicit. The default divides distances by theoretical bounds. The software also distinguishes raw distances from a normalisation based on estimated probabilities. The [authors’ notes](https://github.com/leomrtns/genefam-dist/blob/a49679cbc10c28843ddb285f3e58caa86466072b/README.md) describe the extension of some distances to trees with several tips per species as experimental.

[Minh, Hahn and Lanfear (2020)](https://doi.org/10.1093/molbev/msaa106) define the gene concordance factor for a branch relative to the trees that can resolve it. When comparing published IQ-TREE results for BUSCO markers and less widespread families, the same percentage can represent very different numbers of decisive trees. The treatment of extra copies also matters for comparisons with single-labelled trees.
