# Microbial genomics
Public collections now contain millions of microbial genomes. For some species we have a single genome assembly. For others we have thousands of assemblies from closely related isolates. The choice of a collection can therefore influence what we infer about the distribution and evolutionary history of a gene.

Consider a gene recorded from a hospital isolate and from a river sample. For the isolate we may know which organism carried the gene and where it lay in the assembly. For the river we may know the sampling site and the date in considerable detail, yet have little evidence about the organism from which the sequence came. Both records contribute to a description of the habitats in which the gene occurs. Only one may be suitable for a comparison of its distribution among named species.
## What a genome record represents
A sequencing archive preserves observations from an experiment. A genome collection contains reconstructions based on those observations. Several experiments may concern the same specimen, and two groups can assemble the same reads independently. A comparison of the resulting assemblies tells us something about reconstruction. To count independent observations we must go back to the samples.

An isolate collection such as AllTheBacteria preserves variation among isolates of the same species. In a taxonomic reference collection we may prefer one representative of each lineage. A representative can place that lineage in a tree while lacking a gene found in many of its close relatives. The point at which we select representatives matters as much as the number we retain.

In a metagenome, DNA from many organisms is sequenced together. The fragments that can be assigned to a particular genome form a subset of the sample. A gene catalogue assembled directly from the fragments can therefore include sequences absent from every genome reconstructed from that sample. Logan illustrates the breadth of habitat coverage available from sequencing runs. The collections of gut microbiomes show how the interpretation changes when we know the host and the precise site of sampling.
## What a gene record represents
The same stretch of DNA can appear in many assemblies. A sequence archive can store one copy with a list of its occurrences. A protein catalogue can combine several distinct coding sequences because they translate to the same protein. A family classification can combine proteins whose sequences differ. Each successive grouping obscures some distinctions that may matter for a study.

A pangenome describes the variation observed across a collection of genomes. Some representations record the families found together in each genome. Others retain the order of the sequences along a chromosome. This distinction becomes important when genes from different families occur together in a biosynthetic cluster. A list of families alone cannot tell us which copies were neighbours.

A clinical observation introduces a different unit again. Several measurements may refer to one isolate, and the same measurement may be reported in more than one database. A study of reporting practices and a study of isolate diversity would count these records differently.
## From coverage to comparison
For a survey of habitats we need to know how samples were collected and which organisms could be identified. For a comparison of gene histories we also need to know which copies were retained, how they were aligned and which species are represented in each tree. An apparent difference between habitats can arise when one collection includes every predicted copy and another retains only a representative of each group.

The chapters in this part examine these choices in published collections. The examples include country and collection year in AllTheBacteria, the storage required for membership records in Logan50 and the interpretation of gene families in pangenomes. A requirement as modest as a recorded country can reverse a comparison between collection years.

The review can be read independently of the software described in Part III. We discuss how guenomu could help us infer a species tree and how we could use genefam-dist to assess what individual gene trees tell us about a disputed relationship. The worked examples include comments and identify any remote sources in the code. All figures are available offline.
