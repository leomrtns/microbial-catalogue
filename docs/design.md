# Designing a microbial gene catalogue
A gene catalogue should let us trace a reported gene back to the observations on which a comparison rests. Consider a collection assembled for healthcare studies. The same gene may have been reported from many isolates, several of them collected during one investigation. A researcher comparing sequences may need only one copy of each distinct sequence. A researcher describing geographical coverage needs to know where each isolate came from and how precisely its origin was recorded.

A single local collection can support both studies if the investigator can choose which observations to group together. An assembly belongs in the collection even if it is the only representative of its lineage and has no counterpart in a pangenome. The following design distinguishes what we need to retain in the collection from what we need to extract for a particular comparison.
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

The archive records may describe several sequencing runs for one sample. Conversely, a contig reconstructed from a mixed sample may have no reliable assignment to an individual organism. In that case we can retain the sample association while leaving the organism unresolved. Assigning the entire complement of genes in the sample to a single genome would create a profile for which we have no evidence.
## What belongs in the catalogue
Suppose two hospitals report isolates that agree across all the families of interest. A study of sequence diversity might count one profile. A study of geographical distribution needs both observations. If one source gives only a country and another also reports a collection date, choosing the better documented isolate as the sole representative would lose an observation and could bias estimates of coverage.

The unit we count therefore belongs in the study definition. Keep the original public observations and their provenance locally, subject to the reuse terms of each source. A study extract should identify its parent catalogue, the selection criteria and the unit counted. It can retain the identifiers of excluded or grouped observations so that we can explain how a result changes when the sampling rule changes.

| Information retained locally | Choice made for a study |
| --- | --- |
| Source accession, sample and assembly identifiers, including their relationships across deposits | Count independent samples, assemblies or distinct profiles |
| Each reported value for a specimen attribute, with its source and precision | Decide how to handle conflicting locations, partial dates and missing values |
| Each annotated occurrence and its position on the original contig, including strand | Decide whether two recorded neighbours have sufficient support for the comparison |
| Distinct identifiers for coding DNA and protein sequences, with a link to every occurrence | Compare nucleotide or amino acid identity |
| Reported family assignments and the evidence for each, including uncertain assignments | Choose a family definition and the set of families relevant to the question |
| Biosynthetic regions, their boundaries and the individual loci they overlap | Compare physical neighbourhoods among isolates that share a family profile |
| Published links between clusters and products and the source of each assay | Count characterised clusters, compounds or observations on a particular test system |

Keeping all the source observations is compatible with storing repeated sequences once. The unresolved storage question is how much additional sequence material we should keep locally alongside the compressed assemblies to make frequent family queries affordable.
### Conflicting descriptions of a sample
A hospital can be the collecting institution, the place where the specimen was processed or the affiliation of the depositor. If two reports disagree about location, the accession of the specimen and the meaning of each field are more informative than the number of times each value occurs. A secondary database may simply repeat the first report.

For a geographical comparison we would retain the original wording, the contributing source and the precision of each location. Where two descriptions agree only at country level, the sample may still qualify for a comparison between countries. The disagreement at finer resolution remains part of its history. The same principle applies to a date reported as a year by one source and a month by another.
## Identity depends on the study
A family assignment depends on the classification. For example, the annotation system Bakta ([Schwengers et al., 2021](#ref-schwengers-2021)) can refer to a UniRef50 cluster ([Suzek et al., 2015](#ref-suzek-2015)). A similarity cluster can span a duplication, and the descendants of the two copies may have different distributions. For that reason the original assignment and the evidence for a subsequent classification both belong with the locus.

Consider the complete list of sequences assigned to one family in one assembly, with a separate entry for every locus. Disregard the order of the entries but retain repetitions. The resulting multiset records how many copies of each distinct sequence occur in the family. Two assemblies have identical profiles for a study when these multisets agree for every selected family under the same classification and sequence representation.

A change from coding DNA to amino acids may merge profiles that differ only by synonymous substitutions. Within either representation, equal numbers of copies need not imply equal multiplicities of the individual sequences. Outside the selected families the two assemblies can differ extensively.

An empty multiset makes a claim about the evidence. If annotation failed, or an ambiguous assignment could alter the comparison, we cannot establish identity across the full selection. Comparing only the families assessed in both assemblies poses a further problem. Two successive pairwise comparisons can each find agreement on different subsets, even though the first and last assemblies disagree on a family missing from the middle one. Such agreements cannot define interchangeable representatives.
### Does an ambiguous base count as a match?
The IUPAC symbol R denotes a purine, either A or G. A sequence with R at a particular site is compatible with a sequence carrying A and with another carrying G, all else being equal. Yet A and G disagree. Compatibility therefore lacks the transitivity required to divide a collection into classes of identical sequences.

In their description of uvaia, [de Oliveira Martins et al. (2024)](#ref-deoliveiramartins-2024) distinguish exact agreement from agreement that allows for partial ambiguity. This distinction matters even if our immediate aim is to save space. We can store identical strings once while leaving the treatment of ambiguous positions to the study that requests the sequences.
### Variation within a recorded locus
A homopolymer is a run of the same nucleotide. Two sequences can have the same nucleotides on either side of a run but differ in the length of the run itself. In a catalogue of gene families, both may have exactly the same family label. [de Oliveira Martins et al. (2022)](#ref-deoliveiramartins-2022) discuss this form of variation in their description of Tatajuba.

An interesting question for a comparative study is how often isolates that share a family profile also agree at the corresponding tracts. The comparison needs the original sequence, the identity of the copy and some measure of uncertainty about its length. If a tract is unresolved in one assembly, counting it as a match would exaggerate agreement.
## Two meanings of neighbourhood
A neighbourhood defined by gene content groups genomes that carry the same complement of selected families. It can encompass organisms with different copy numbers, sequences or gene orders. This grouping is useful when asking how much variation remains among genomes with the same complement.

A physical neighbourhood describes the positions of loci on a chromosome, plasmid or assembled contig. An assembly break can leave the relationship between two loci unresolved. Keeping the original coordinates and the evidence for joining contigs lets us distinguish observed order from order inferred from a reference.

Biosynthetic gene clusters illustrate the difference. Several families may contribute to a single region. A prediction can overlap an annotated locus, a publication can associate a characterised cluster with a compound, and a separate experiment can measure the activity of that compound. The organism used in the assay may differ from the producer. Counting publications after joining all these observations would give the most extensively studied regions the greatest weight.

One way to avoid this weighting is to keep a separate table of associations and give each association a key. A citation can then refer to that key without adding another association. A [worked comparison of accession pairs and citations](results.md#what-a-link-counts) illustrates the effect on the denominator.
## References
<a id="ref-deoliveiramartins-2022"></a>de Oliveira Martins, L., Bloomfield, S., Stoakes, E., Grant, A. J., Page, A. J. and Mather, A. E. (2022). Tatajuba: exploring the distribution of homopolymer tracts. *NAR Genomics and Bioinformatics 4, lqac003*. [doi:10.1093/nargab/lqac003](https://doi.org/10.1093/nargab/lqac003)

<a id="ref-deoliveiramartins-2024"></a>de Oliveira Martins, L., Mather, A. E. and Page, A. J. (2024). Scalable neighbour search and alignment with uvaia. *PeerJ 12, e16890*. [doi:10.7717/peerj.16890](https://doi.org/10.7717/peerj.16890)

<a id="ref-schwengers-2021"></a>Schwengers et al. (2021). Bakta: rapid and standardized annotation of bacterial genomes via alignment-free sequence identification. *Microbial Genomics 7, 000685*. [doi:10.1099/mgen.0.000685](https://doi.org/10.1099/mgen.0.000685)

<a id="ref-suzek-2015"></a>Suzek et al. (2015). UniRef clusters: a comprehensive and scalable alternative for improving sequence similarity searches. *Bioinformatics 31, 926–932*. [doi:10.1093/bioinformatics/btu739](https://doi.org/10.1093/bioinformatics/btu739)
