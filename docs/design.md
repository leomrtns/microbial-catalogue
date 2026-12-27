# Designing a microbial gene catalogue
A catalogue for healthcare studies should let us trace a reported gene back to the observations on which a comparison rests. The same gene may have been reported from many isolates, several of them collected during one investigation. A researcher comparing sequences may need only one copy of each distinct sequence. A researcher describing geographical coverage needs to know where each isolate came from and how precisely its origin was recorded.

We therefore envisage one local collection from which researchers can derive smaller collections for particular studies. The [metadata pilot](catalogue.md#local-workflow) implements the first part of this design. The relationships between sequences, individual loci and families described below remain proposals.
## From a sample to a family
The path from an isolate to a gene family passes through several records. A second assembly of the same material can change the annotation. Reclassifying a locus can change its family assignment without changing the assembly. Preserving these relationships allows us to identify which comparison depends on which decision.

| Record | What identifies the observation | What can vary independently |
| --- | --- | --- |
| Sample | Source archive and sample accession | Reported location, date, precision and study membership |
| Assembly | Assembly identifier and version, linked to the source material | Assembly method, quality assessment and taxonomic assignment |
| Contig | Original identifier within an assembly | Orientation and placement in a reconstruction |
| Gene occurrence | Locus within a particular annotation of the assembly | Boundaries, strand, coding sequence and translation |
| Sequence | Exact string in a specified alphabet | Number and locations of occurrences |
| Family assignment | Occurrence, classification and edition | Evidence for membership and competing assignments |
| Genomic region | Assembly, source annotation and region identifier | Predicted boundaries and membership of individual loci |

The [archive records](genomes.md#samples-runs-and-assemblies) may describe several sequencing runs for one sample. Conversely, a contig reconstructed from a [mixed sample](logan.md#run-and-sample-metadata) may have no reliable assignment to an individual organism. In that case we can retain the sample association while leaving the organism unresolved. Assigning the entire complement of genes in the sample to a single genome would create a profile for which we have no evidence.
## Identity depends on the study
A starting estimate of 20,000 families gives some indication of the intended scale. The selection remains open. [UniRef50 and Bakta](families.md#what-bakta-records) offer a way to relate annotations to a common classification. A similarity cluster can span a duplication, and the descendants of the two copies may have different distributions. For that reason the original assignment and the evidence for a subsequent classification both belong with the locus.

Consider the complete list of sequences assigned to one family in one assembly, with a separate entry for every locus. Disregard the order of the entries but retain repetitions. The resulting multiset records how many copies of each distinct sequence occur in the family. Two assemblies have identical profiles for a study when these multisets agree for every selected family under the same classification and sequence representation.

A change from coding DNA to amino acids may merge profiles that differ only by synonymous substitutions. Within either representation, [equal numbers of copies](catalogue.md#copies-paralogues-and-identity) need not imply equal multiplicities of the individual sequences. Outside the selected families the two assemblies can differ extensively.

An empty multiset makes a claim about the evidence. If annotation failed, or an ambiguous assignment could alter the comparison, we cannot establish identity across the full selection. Comparing only the families assessed in both assemblies poses a further problem. Two successive pairwise comparisons can each find agreement on different subsets, even though the first and last assemblies disagree on a family missing from the middle one. Such agreements cannot define interchangeable representatives.
## Two meanings of neighbourhood
A neighbourhood defined by gene content groups genomes that carry the same complement of selected families. It can encompass organisms with different copy numbers, sequences or gene orders. This grouping is useful when asking how much variation remains among genomes with the same complement.

A physical neighbourhood describes the positions of loci on a chromosome, plasmid or assembled contig. An assembly break can leave the relationship between two loci unresolved. Keeping the original coordinates and the evidence for joining contigs lets us distinguish observed order from order inferred from a reference.

[Biosynthetic gene clusters](families.md#biosynthetic-gene-clusters) illustrate the difference. Several families may contribute to a single region. A prediction can overlap an annotated locus, a publication can associate a characterised cluster with a compound, and a separate experiment can measure the activity of that compound. The [organism used in the assay](specialist.md#mibig-and-compound-activity) may differ from the producer. Counting publications after joining all these observations would give the most extensively studied regions the greatest weight.
## What a link counts
The [MITE database](specialist.md#mite-cross-references) links entries for tailoring enzymes to [MIBiG records](specialist.md#mibig-and-compound-activity) for characterised biosynthetic gene clusters. These links illustrate the same counting problem. One accession pair may have several citations. One citation may support several pairs. The following example reads the [shared projections](sources.md#linked-tables) from the repository root with Python. It requires no downloads.

```python
import csv
from pathlib import Path

# Keep both identifiers so that each citation resolves to one association.
folder = Path("results/linked-metadata")

def pairs(filename):
    with (folder / filename).open(encoding="utf-8", newline="") as stream:
        return [(r["mibig_id"], r["mite_id"]) for r in csv.DictReader(stream)]

links = pairs("mibig_links.csv")
citations = pairs("link_references.csv")
# Check uniqueness in the parent and membership of every cited pair.
assert len(set(links)) == len(links)
assert set(citations) <= set(links)
print(len(citations), len(set(citations)), len({key for key, _ in links}))
```

The 529 citation rows refer to 357 distinct pairs. Across the full list of pairs there are 172 distinct MIBiG accessions. Counting only pairs would omit the [206 MITE entries with no recorded link](results.md#linked-metadata). To include those entries we need the separate inventory of MITE identifiers. These figures refer to MITE 1.33 and its references to MIBiG 4.0.1.
## Storage and access
Many questions about the distribution of families concern identifiers and counts. For these, a local table of occurrences could spare us repeated reads of the sequence archives. The same rows could support a presence matrix, a matrix of copy numbers or an inventory of the loci corresponding to the tips of a gene tree. The [pilot’s Parquet tables](catalogue.md#adding-tables) illustrate how to keep relationships separate from the material they describe.

The cost of retrieving the sequences depends on how they are distributed across files. Coordinates would let us recover a coding sequence from an assembly if we retain the original coordinate convention, strand and annotation version. An index over distinct coding or protein sequences would occupy additional space but could reduce the number of archives read for a single family. Even with such an index we would still need the correspondence between every sequence and its occurrences.

The [storage decisions](decisions.md#sequence-storage) depend on measurements on the intended hardware. In particular, the cost of reading one complete genome gives little indication of the cost of reading a small amount from each of many archives.
## From loci to trees
For a family with paralogues, the correspondence between a tree tip and a particular occurrence determines whether that tip represents the copy inside a region of interest. Replacing all copies by a shared sequence identifier would lose that correspondence. Different gene trees can also share a history of transfer or inheritance through physical linkage.

In the [proposed comparisons of linked families](families.md#linked-gene-histories), we would use genefam-dist to measure the distances of individual gene trees to alternative species trees. With guenomu we could then examine how the inferred species relationships change when we omit a whole neighbourhood. They require information about which occurrences contributed to each tree. The metadata audit establishes the integrity of the imported tables. These phylogenomic comparisons remain open.
