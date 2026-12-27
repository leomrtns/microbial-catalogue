# Designing a microbial gene catalogue
What should an entry in a microbial gene catalogue represent? If we look up a DNA sequence we may want to know which organism it came from. If we find the same sequence in several organisms, we may also want to know where and when each one was sampled.

Part III concerns the design of a gene catalogue for use in more than one study. We begin with the information needed to trace each member of a gene family back to its position in a genome and, where possible, to the original specimen. Once we know which relationships we need to preserve, we can consider how to store and retrieve the sequences themselves.

Imagine that two laboratories report exactly the same gene sequence in isolates collected at different hospitals. When we compare sequences, we may want to include that sequence only once. When we describe where the gene occurs, we need both observations. We also need to know how precisely each laboratory recorded the place of collection.

Even within one hospital, several isolates may come from the same investigation. If we know which isolates the investigators sampled together, we can take this into account when deciding which observations to treat as independent.

If the curators of a catalogue keep the original observations, researchers can group them differently in each study. Even a genome assembly that is the only representative of its lineage has a place in such a collection. Its inclusion need not depend on whether anyone has assembled a pangenome for that lineage.
## From a sample to a family
Researchers may assemble the reads from one isolate more than once. If they obtain different assemblies, they may also predict different gene boundaries. Even when they agree about the assembly and the position of a gene, they may assign it to different families. To understand why two counts differ, we need to know at which of these steps the researchers made different choices.

A *gene occurrence* is one annotated copy at a particular position, or *locus*. Two occurrences can have identical sequences. To distinguish them we need an identifier for each occurrence that will still refer to the same copy if someone revises its family assignment. Similarly, the identifier for a sample should remain the same if a curator corrects the collection date.

| Record | How to identify it | What else to record |
| --- | --- | --- |
| Sample | Source archive and sample accession | Reported location, date, precision and study membership |
| Assembly | Assembly identifier and version, linked to the source material | Assembly method, quality assessment and taxonomic assignment |
| Contig | Original identifier within an assembly | Orientation and placement in a reconstruction |
| Gene occurrence | Locus within a particular annotation of the assembly | Boundaries, strand, coding sequence and translation |
| Sequence | Exact string in a specified alphabet | Number and locations of occurrences |
| Family assignment | Gene occurrence, classification and version of that classification | Evidence for membership and competing assignments |
| Genomic region | Assembly, source annotation and region identifier | Predicted boundaries and membership of individual loci |

A single sample may have been sequenced several times. There may also be many organisms in one environmental sample. We may know which sample a contiguous stretch of assembled sequence, or *contig*, came from even if we cannot identify the organism. We can record the sample and leave the organism unspecified. We have no grounds for assigning all the genes in that sample to one genome.
## What belongs in the catalogue
Suppose we have one isolate from each hospital and they agree in every gene family we chose to compare. In a study of sequence diversity we might count that combination of sequences, or *profile*, just once. If we kept only the better documented isolate, we would lose the record of the other hospital’s contribution. For instance, if only one laboratory reported a date as well as a country, we would have a date for the one isolate we kept. We would lose sight of the fact that only half the original isolates had a recorded date.

Where the terms of reuse permit, the curator can keep the original observations and their sources. Researchers using that catalogue can then identify the version they used, state what they counted and explain how they selected the records. A list of which records they grouped together or excluded is particularly useful when they need to explain why a change in the sampling rule altered a result.

| Information retained in the catalogue | Choice made for a study |
| --- | --- |
| Source accession, sample and assembly identifiers, including their relationships across deposits | Count independent samples, assemblies or distinct profiles |
| Each reported value for a specimen attribute, with its source and precision | Decide how to handle conflicting locations, partial dates and missing values |
| Each annotated occurrence and its position on the original contig, including strand | Decide whether to include neighbouring genes whose order was inferred across a gap in an assembly |
| Distinct identifiers for coding DNA and protein sequences, with a link to every occurrence | Compare nucleotide or amino acid identity |
| Reported family assignments and the evidence for each, including uncertain assignments | Choose a family definition and the set of families relevant to the question |
| Biosynthetic regions, their boundaries and the individual loci they overlap | Compare physical neighbourhoods among isolates that share a family profile |
| Published links between clusters and products and the source of each assay | Count characterised clusters, compounds or observations on a particular test system |

We can store a sequence once and still keep a record of every occurrence. A separate copy of the sequences alongside the compressed assemblies would take up extra space. Whether the expense is justified depends in part on how much time we save when retrieving all the members of a family.
### Conflicting descriptions of a sample
If an archive record names a hospital, did someone collect the specimen there, process it there or simply work there when they deposited the data? Check the specimen accession and the meaning of each location field before treating two reports as contradictory. Counting how often each location appears can be misleading. Several databases may have copied the same report.

For each account it is useful to keep the original wording and note who supplied it and how precisely they identified the place. If two sources agree on the country but disagree on the town, we can include the sample in a comparison between countries and retain the disagreement about the town. Similarly, if one source gives only a year and another specifies a month in that year, we can use the year without discarding the more precise date.
## Identity depends on the study
When we assign two proteins to the same family, we need to say how we defined the family. For example, in annotations made with Bakta ([Schwengers et al., 2021](#ref-schwengers-2021)) we may find a reference to a UniRef50 cluster ([Suzek et al., 2015](#ref-suzek-2015)). In one such cluster we may find descendants of both copies of an ancestral gene that was duplicated. The two sets of descendants may occur in different groups of organisms. If we decide to distinguish them, we should keep the original cluster assignment at each locus and record the evidence for the new classification.

For one family in one assembly, list the sequences of all the copies, one per locus. Keep repeated sequences and ignore the order of the list. Mathematicians call such a collection a *multiset*. Unlike a set, a multiset distinguishes a sequence that occurs once from the same sequence occurring twice.

We define the *profile* of an assembly for a particular study by making one such list for each selected family. Two profiles are identical if the lists agree for every family, including the number of occurrences of each sequence. We must use the same classification and compare the same kind of sequence in both assemblies.

Equal numbers of copies in a family can conceal differences in how many times each sequence occurs. We also need to decide whether to compare the coding DNA or its translation. If two coding sequences differ only by synonymous substitutions, we would distinguish them when comparing DNA but count them together when comparing proteins. Even if two profiles agree exactly for the selected families, the assemblies may differ extensively elsewhere.

When is it legitimate to leave a family’s list empty? We would do so only if we had assessed the family and found no copies. If annotation failed, or if an uncertain assignment could change the comparison, we would leave the profile unresolved.

One might compare just the families assessed in both assemblies. Consider three assemblies, A, B and C. For one family, A and C differ, and we have no result for B. The other families agree in all three assemblies. If we ignored the missing result, we would call A and B identical, and B and C identical, even though we know that A and C differ. We could no longer use any one of the three to represent the whole group.
### Does an ambiguous base count as a match?
The International Union of Pure and Applied Chemistry (IUPAC) specifies a code for ambiguous bases in DNA. In this code R denotes a purine, either A or G. Imagine three sequences that differ at one site only. At that site the first has A, the second R and the third G. Either A or G is compatible with R, yet A and G disagree with each other. This is another example of a relation that lacks *transitivity*. Agreement between the first two sequences and between the last two does not imply agreement between the first and the last.

In their description of uvaia, [de Oliveira Martins et al. (2024)](#ref-deoliveiramartins-2024) distinguish exact agreement from agreement that allows for partial ambiguity. To save space we can store identical strings once. Researchers using the catalogue can then decide how to interpret ambiguous positions for each comparison.
### Variation within a recorded locus
In a *homopolymer*, the same nucleotide occurs several times in succession. Two copies of a gene can differ in the length of such a run but agree on either side of it. We might assign them to the same family even though their DNA sequences differ. [de Oliveira Martins et al. (2022)](#ref-deoliveiramartins-2022) discuss this variation in their description of Tatajuba.

Among isolates with the same families, how often do corresponding copies agree in the length of these runs? To investigate this we would need the original sequences, a way to identify the corresponding copies and an estimate of the uncertainty in each length. If the length was unresolved in one assembly, counting it as a match would exaggerate agreement.
## Two meanings of neighbourhood
We sometimes describe genomes as neighbours because they contain the same gene families. This is a useful grouping if we want to find out how much variation remains among genomes with the same *gene content*. The genomes may differ in the number of copies, the sequences of those copies or their order.

When we describe the *physical neighbourhood* of a gene, we mean the loci close to it on a chromosome, plasmid or contig. If two genes lie on different contigs, we may have to infer their order by comparison with a reference genome. We can distinguish this inference from the order observed within a contig if we keep the original coordinates and the evidence for joining the contigs.

A biosynthetic gene cluster is a group of neighbouring genes involved in the production of a compound. Genes from several families may occur together in a predicted cluster. We can record which annotated loci overlap the predicted region. In a separate experiment, researchers may have identified a compound produced by a characterised cluster. Others may have tested the activity of the compound on an organism quite different from the producer.

These are separate observations. If we combine the records and count one row per publication, we give the most weight to the regions that researchers have studied most extensively.

Suppose two papers associate the same cluster with the same product. In a catalogue of clusters and products, we can assign one identifier to that association and cite both papers under it. A single paper may also describe several associations. With a separate identifier for each association we can count how many products have been attributed to a particular cluster, regardless of how many papers we found about each product.
## References
<a id="ref-deoliveiramartins-2022"></a>de Oliveira Martins, L., Bloomfield, S., Stoakes, E., Grant, A. J., Page, A. J. and Mather, A. E. (2022). Tatajuba: exploring the distribution of homopolymer tracts. *NAR Genomics and Bioinformatics 4, lqac003*. [doi:10.1093/nargab/lqac003](https://doi.org/10.1093/nargab/lqac003)

<a id="ref-deoliveiramartins-2024"></a>de Oliveira Martins, L., Mather, A. E. and Page, A. J. (2024). Scalable neighbour search and alignment with uvaia. *PeerJ 12, e16890*. [doi:10.7717/peerj.16890](https://doi.org/10.7717/peerj.16890)

<a id="ref-schwengers-2021"></a>Schwengers et al. (2021). Bakta: rapid and standardized annotation of bacterial genomes via alignment-free sequence identification. *Microbial Genomics 7, 000685*. [doi:10.1099/mgen.0.000685](https://doi.org/10.1099/mgen.0.000685)

<a id="ref-suzek-2015"></a>Suzek et al. (2015). UniRef clusters: a comprehensive and scalable alternative for improving sequence similarity searches. *Bioinformatics 31, 926–932*. [doi:10.1093/bioinformatics/btu739](https://doi.org/10.1093/bioinformatics/btu739)
