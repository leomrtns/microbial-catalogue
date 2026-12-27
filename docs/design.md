# Designing a microbial gene catalogue
Two laboratories may report exactly the same gene sequence in isolates collected at different hospitals. When we compare sequences, we may want to include that sequence only once. When we describe where the gene occurs, we need both observations. We also need to know how precisely each laboratory recorded the place of collection.

Even within one hospital, several isolates may come from the same investigation. If we know which isolates the investigators sampled together, we can take this into account when deciding which observations to treat as independent.

We propose to keep the observations in one local catalogue and decide which ones to group together for each study. We would include an assembly even if it were the only representative of its lineage and nobody had yet included a relative in a pangenome. A reader should be able to trace a gene in a comparison back to every isolate in which it was reported.
## From a sample to a family
Researchers may assemble the reads from one isolate more than once. If they obtain different assemblies, they may also predict different gene boundaries. Even when they agree about the assembly and the position of a gene, they may assign it to different families. To understand why two counts differ, we need to know at which of these steps the researchers made different choices.

The table below lists the records we would keep. A *gene occurrence* is one annotated copy at a particular position, or locus. Two occurrences can have identical sequences.

| Record | What identifies the observation | What can vary independently |
| --- | --- | --- |
| Sample | Source archive and sample accession | Reported location, date, precision and study membership |
| Assembly | Assembly identifier and version, linked to the source material | Assembly method, quality assessment and taxonomic assignment |
| Contig | Original identifier within an assembly | Orientation and placement in a reconstruction |
| Gene occurrence | Locus within a particular annotation of the assembly | Boundaries, strand, coding sequence and translation |
| Sequence | Exact string in a specified alphabet | Number and locations of occurrences |
| Family assignment | Gene occurrence, classification and version of that classification | Evidence for membership and competing assignments |
| Genomic region | Assembly, source annotation and region identifier | Predicted boundaries and membership of individual loci |

Several sequencing runs may refer to the same sample. Conversely, one environmental sample may contain many organisms. We may know which sample a contig came from without knowing which organism it came from. In that case we would record the sample and leave the organism unspecified. We have no grounds for assigning all the genes in the sample to one genome.
## What belongs in the catalogue
Now suppose the isolates from the two hospitals agree in every gene family we chose to compare. In a study of sequence diversity we might count that combination of sequences, or *profile*, just once. If we kept only the better documented isolate, we would lose the record of the other hospital’s contribution. For instance, if only one laboratory reported a date as well as a country, we would have a date for the one isolate we kept. We would lose sight of the fact that only half the original isolates had a recorded date.

Wherever the terms of reuse permit, we propose to keep the original observations and their sources. For each study we would identify the version of the catalogue we used, state what we counted and explain how we selected the records. With a list of the records we grouped or excluded, we could explain why the result changed when we changed the sampling rule.

| Information retained locally | Choice made for a study |
| --- | --- |
| Source accession, sample and assembly identifiers, including their relationships across deposits | Count independent samples, assemblies or distinct profiles |
| Each reported value for a specimen attribute, with its source and precision | Decide how to handle conflicting locations, partial dates and missing values |
| Each annotated occurrence and its position on the original contig, including strand | Decide whether two recorded neighbours have sufficient support for the comparison |
| Distinct identifiers for coding DNA and protein sequences, with a link to every occurrence | Compare nucleotide or amino acid identity |
| Reported family assignments and the evidence for each, including uncertain assignments | Choose a family definition and the set of families relevant to the question |
| Biosynthetic regions, their boundaries and the individual loci they overlap | Compare physical neighbourhoods among isolates that share a family profile |
| Published links between clusters and products and the source of each assay | Count characterised clusters, compounds or observations on a particular test system |

We can store a sequence once and still keep a record of every occurrence. A separate copy of the sequences alongside the compressed assemblies would take up extra space. We have yet to measure how much we would need, or how much time we might save when retrieving all the members of one family.
### Conflicting descriptions of a sample
If an archive record names a hospital, did someone collect the specimen there, process it there or simply work there when they deposited the data? Check the specimen accession and the meaning of each location field before treating two reports as contradictory. Counting how often each location appears can be misleading. Several databases may have copied the same report.

For each account we would keep the original wording and record who supplied it and how precisely they identified the place. If two sources agree on the country but disagree on the town, we can include the sample in a comparison between countries and retain the disagreement about the town. Similarly, if one source gives only a year and another specifies a month in that year, we can use the year without discarding the more precise date.
## Identity depends on the study
When we assign two proteins to the same family, we need to say how we defined the family. For example, in annotations made with Bakta ([Schwengers et al., 2021](#ref-schwengers-2021)) we may find a reference to a UniRef50 cluster ([Suzek et al., 2015](#ref-suzek-2015)). In one such cluster we may find descendants of both copies of an ancestral gene that was duplicated. The two sets of descendants may occur in different groups of organisms. If we decide to distinguish them, we should keep the original cluster assignment at each locus and record the evidence for the new classification.

For one family in one assembly, list the sequences of all the copies, one per locus. Keep repeated sequences and ignore the order of the list. Mathematicians call such a collection a *multiset*. Unlike a set, a multiset distinguishes a sequence that occurs once from the same sequence occurring twice.

We define the *profile* of an assembly for a particular study by making one such list for each selected family. Two profiles are identical if the lists agree for every family, including the number of occurrences of each sequence. We must use the same classification and compare the same kind of sequence in both assemblies.

Equal numbers of copies in a family can conceal differences in how many times each sequence occurs. We also need to decide whether to compare the coding DNA or its translation. If two coding sequences differ only by synonymous substitutions, we would distinguish them when comparing DNA but count them together when comparing proteins. Even if two profiles agree exactly for the selected families, the assemblies may differ extensively elsewhere.

When is it legitimate to leave a family’s list empty? We would do so only if we had assessed the family and found no copies. If annotation failed, or if an uncertain assignment could change the comparison, we would leave the profile unresolved.

One might compare just the families assessed in both assemblies. Consider three assemblies, A, B and C. For one family, A and C differ, and we have no result for B. The other families agree in all three assemblies. If we ignored the missing result, we would call A and B identical, and B and C identical, even though we know that A and C differ. We could no longer use any one of the three to represent the whole group.
### Does an ambiguous base count as a match?
In the IUPAC notation for DNA, R denotes a purine, either A or G. Imagine three sequences that differ at one site only. At that site the first has A, the second R and the third G. Either A or G is compatible with R, yet A and G disagree with each other. This is another example of a relation that lacks *transitivity*. Agreement between the first two sequences and between the last two does not imply agreement between the first and the last.

In their description of uvaia, [de Oliveira Martins et al. (2024)](#ref-deoliveiramartins-2024) distinguish exact agreement from agreement that allows for partial ambiguity. To save space we can store identical strings once. Researchers using the catalogue can then decide how to interpret ambiguous positions for each comparison.
### Variation within a recorded locus
In a *homopolymer*, the same nucleotide occurs several times in succession. Two copies of a gene can differ in the length of such a run but agree on either side of it. We might assign them to the same family even though their DNA sequences differ. [de Oliveira Martins et al. (2022)](#ref-deoliveiramartins-2022) discuss this variation in their description of Tatajuba.

Among isolates with the same families, how often do corresponding copies agree in the length of these runs? To investigate this we would need the original sequences, a way to identify the corresponding copies and an estimate of the uncertainty in each length. If the length was unresolved in one assembly, counting it as a match would exaggerate agreement.
## Two meanings of neighbourhood
We sometimes describe genomes as neighbours because they contain the same gene families. This is a useful grouping if we want to find out how much variation remains among genomes with the same *gene content*. The genomes may differ in the number of copies, the sequences of those copies or their order.

In a *physical neighbourhood*, we are concerned with how close two loci lie on a chromosome, plasmid or assembled contig. If an assembly breaks between the loci, we may have to infer their order by comparison with a reference. To distinguish that inference from the order observed within a contig, we would keep the original coordinates and record the evidence for joining the contigs.

Several families may occur together in a predicted biosynthetic gene cluster. We can record which annotated loci overlap the predicted region. In a separate experiment, researchers may have identified a compound produced by a characterised cluster. Others may have tested the activity of the compound on an organism quite different from the producer.

These are separate observations. If we combine all the records and count one row per publication, we give the most weight to the regions that researchers have studied most extensively.

We can give each association its own identifier in a table and cite that identifier whenever we add a reference. We can then count associations and publications separately, as in the [worked comparison of accession pairs and citations](results.md#what-a-link-counts).
## References
<a id="ref-deoliveiramartins-2022"></a>de Oliveira Martins, L., Bloomfield, S., Stoakes, E., Grant, A. J., Page, A. J. and Mather, A. E. (2022). Tatajuba: exploring the distribution of homopolymer tracts. *NAR Genomics and Bioinformatics 4, lqac003*. [doi:10.1093/nargab/lqac003](https://doi.org/10.1093/nargab/lqac003)

<a id="ref-deoliveiramartins-2024"></a>de Oliveira Martins, L., Mather, A. E. and Page, A. J. (2024). Scalable neighbour search and alignment with uvaia. *PeerJ 12, e16890*. [doi:10.7717/peerj.16890](https://doi.org/10.7717/peerj.16890)

<a id="ref-schwengers-2021"></a>Schwengers et al. (2021). Bakta: rapid and standardized annotation of bacterial genomes via alignment-free sequence identification. *Microbial Genomics 7, 000685*. [doi:10.1099/mgen.0.000685](https://doi.org/10.1099/mgen.0.000685)

<a id="ref-suzek-2015"></a>Suzek et al. (2015). UniRef clusters: a comprehensive and scalable alternative for improving sequence similarity searches. *Bioinformatics 31, 926–932*. [doi:10.1093/bioinformatics/btu739](https://doi.org/10.1093/bioinformatics/btu739)
