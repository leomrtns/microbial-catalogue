# Pangenomes
The pangenome of a collection comprises the genetic material found across its members. A species can acquire a larger recorded pangenome when additional isolates are sampled, even if the isolates already in the collection are left unchanged. A family common in one intensively sampled lineage may seem widespread until the sampling extends to other lineages.
## Pangenomes and gene families
A table with one row per family and one column per genome describes family membership. A graph can also preserve which families occur next to one another. When the vertices represent segments of aligned sequence instead, a path through the graph can describe part or all of a particular genome. The meaning of an edge depends on this choice.
### PanGBank and PPanGGOLiN
[Mainguy et al. (2026)](https://doi.org/10.1093/nar/gkag948) computed the microbial pangenomes in [PanGBank](https://pangbank.genoscope.cns.fr/) with PPanGGOLiN. Their [collections](https://github.com/labgem/PanGBank-cli/blob/de27e2efca274799d9da927dcd10d09f9525001d/README.md) include genomes from the Genome Taxonomy Database (GTDB) and a subset of the RefSeq reference sequences. A family present in every RefSeq assembly of a species may occur less consistently across the wider collection. The identity of the assemblies in each comparison matters particularly for species with many isolates from a single study.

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
## Other representations
| Resource | Observations represented | Consequence for this catalogue |
| --- | --- | --- |
| [Panaroo](https://doi.org/10.1186/s13059-020-02090-4) | Gene clusters and their genomic context, with corrections for annotation and assembly errors | The [output descriptions](https://github.com/gtonkinhill/panaroo/blob/master/docs/gettingstarted/output.md) distinguish the graph, a binary matrix, gene identifiers and core alignments. A disagreement in family counts can arise during correction of a split gene. |
| [panX](https://doi.org/10.1093/nar/gkx977) | Families accompanied by alignments and trees, with a separate strain phylogeny | The [authors](https://github.com/neherlab/pan-genome-analysis) describe splitting clusters using phylogenetic information, including some paralogues. Two trees for two resulting groups can describe different parts of what UniRef50 treats as one family. |
| [PanGraph](https://doi.org/10.1099/mgen.0.001034) | Genomes as paths through blocks of homologous sequence, with alignments within blocks | A block can end within a gene, span several genes or recur on a path. The number of blocks and the number of gene copies can therefore differ. |
| [PanGenome Graph Builder (PGGB)](https://doi.org/10.1038/s41592-024-02430-3) | Sequences as paths through a graph derived from alignments | A shared segment expresses a proposed correspondence between sequences. Assessing the support for an aligned site requires the underlying sequence comparison. |

![Three genomes and the paths they follow through shared PanGraph blocks](figures/pangraph-paths.png)

*Paths through shared sequence blocks.* The pink block occurs in C and the purple block in A. A walk through the graph can include both, although none of the three genomes does. [PanGraph glossary](https://github.com/neherlab/pangraph/blob/c6c3c5df61743b0cd725d2024db6c6d1828fbb5b/docs/docs/glossary.md), © 2022 Neher Lab, [MIT licence](sources.md#upstream-licences), unchanged.

Panaroo, [PanGraph](https://github.com/neherlab/pangraph) and [PGGB](https://github.com/pangenome/pggb) distribute their software under the MIT licence. The panX authors provide source code and browsable examples. Bulk reuse terms for the examples remain unclear.
## PanMAN and Panmap
In the *pangenome mutation-annotated network* (PanMAN) of [Walia et al. (2026)](https://doi.org/10.1038/s41588-025-02478-7), each component tree (PanMAT) stores a root sequence. Its branches record inferred substitutions, insertions, deletions and structural rearrangements. Edges between trees can represent recombination or horizontal gene transfer. A single annotation on an ancestral branch can describe a change shared by thousands of descendants. This form of compression is of particular interest for the densely sampled species in AllTheBacteria.

Duplicated blocks can share a consensus sequence while occupying distinct positions in a PanMAT (Fig. 2). The authors’ utility, `panmanUtils`, can export the sequences at the tips and the reconstructed ancestral sequences in FASTA format. It can also export a whole-genome alignment for each tree in MAF format, with one alignment block per inferred homologous block. For a family with two identical copies, the sequence alone leaves their positions ambiguous.

For fragmented assemblies, Walia and colleagues describe how a reference genome guides the ordering of contigs. They remove apparent deletions attributable to assembly gaps. Two genes on opposite sides of such a gap may appear adjacent because of the reference order. For each locus annotated by Bakta we would retain the original contig, interval and strand and distinguish neighbours on the same contig from those inferred across a gap.

[Kramer et al. (2026, preprint)](https://www.biorxiv.org/content/10.64898/2026.03.29.711974v2) developed [Panmap](https://github.com/amkram/panmap/blob/1dbd2754e345a225386e7e54d15cdd8d3fd781a5/docs/index.md) to place samples in an existing PanMAN. The Panmap index records how the set of short sequences (*k*-mers) selected for comparison changes along each branch. For a single isolate, the closest reference for read alignment and variant calling can be a sampled genome or an inferred ancestor. For mixed samples, Panmap assigns reads to nodes and estimates haplotype abundances.

In the placement experiment with real reads, the authors withheld each test genome in turn. They compared the parsimony cost at the node chosen by Panmap with the cost at the genome’s original position (Fig. 2). An equal or lower cost scored zero. Several distinct placements can therefore receive the best score. Two isolates placed at the same node can still differ in gene copy number.

Walia and colleagues deposited the [PanMAN files on Zenodo](https://doi.org/10.5281/zenodo.17781629). Kramer and colleagues used several of these files for their benchmarks. Reuse terms for the deposited genomes remain unverified here. The authors distribute the [PanMAN software](https://github.com/TurakhiaLab/PanMAN) under the [MIT licence](https://github.com/TurakhiaLab/PanMAN/blob/475d70bc608253bba3c86ef8d29a0947c56bb9ff/LICENSE) and [Panmap](https://github.com/amkram/panmap) under [GPLv3](https://github.com/amkram/panmap/blob/1dbd2754e345a225386e7e54d15cdd8d3fd781a5/LICENSE).
## Alignment and homology
An edge in a family graph records adjacency. A sequence graph can encode a multiple alignment, which is a hypothesis about homology. Several incompatible alignments may preserve all the original sequences as paths.

Consider two genomes with closely related tandem copies. An alignment may pair the first copy in one genome with the second in the other and still have few mismatches. The phylogenetic interpretation depends on which copies descend from the same ancestral locus. Even with the copies correctly paired, the position of gaps within each copy may remain uncertain.

The choice of ancestral reconstruction also affects compression. [Walia et al. (2026, p. 450)](https://doi.org/10.1038/s41588-025-02478-7) report that their likelihood-based PanMAN files were 2.4 to 7 times as large as those obtained with Fitch parsimony (p. 450). For a given tree and alignment, parsimony minimises the number of changes to encode. A smaller file consequently gives little indication of how well the inferred ancestors represent the history of a particular gene.

[Wong, Suchard and Huelsenbeck (2008)](https://doi.org/10.1126/science.1151532) showed how alignment uncertainty can change phylogenetic conclusions. Retaining each family’s alignment and the copies used in its tree lets us distinguish uncertainty about positional homology from disagreement about the loci included. A single support value from a concatenated core alignment obscures both effects.
