# Marker genes and protein domains
A survey of lakes reports a group of microorganisms at every site. A second survey finds the same group in only half the lakes. The first team classified short stretches of ribosomal RNA genes. The second looked for relatives of a set of reference genomes. Even if the teams examined the same samples, they may have drawn the boundary of the group in different places.
## What a marker can resolve
A marker is a region that we can recognise and compare across organisms. Conserved parts of the small subunit ribosomal RNA gene help us identify corresponding positions across distant lineages. At other positions the sequence varies among close relatives. Two organisms that differ in the full gene may be indistinguishable over the shorter region recorded in a survey.

The [SILVA](https://www.arb-silva.de/) collections include aligned small and large subunit ribosomal RNA sequences from all three domains of life. [Quast et al. (2013)](#ref-quast-2013) describe the curation of these alignments and the distinction between comprehensive and reference collections. An alignment with broad coverage is useful when asking how far a marker extends across the tree. For a comparison of named species we also need to know how the names were assigned.

The Ribosomal Database Project provides a different perspective on identification. In the classifier of [Wang et al. (2007)](#ref-wang-2007), the evidence for a taxonomic assignment comes from the frequencies of short words in labelled reference sequences. Confidence in a genus assignment depends on the genera represented in the training set. A high score alone gives little indication of how many species within that genus share the observed sequence.
### When a sequence occurs several times
A bacterium can have several ribosomal operons. Identical copies contribute repeatedly to the number of marker molecules in a sample. Distinct copies may contribute several sequences to a catalogue even when they came from the same cell. [de Oliveira Martins et al. (2020)](#ref-deoliveiramartins-2020) examined how far longer stretches of the operon could resolve bacterial taxa. In a comparison of surveys, recording the region that the sequences share is just as important as identifying the gene.
## Microbial eukaryotes
For many protists we have a small subunit ribosomal RNA sequence and little other genomic information. [Guillou et al. (2013)](#ref-guillou-2013) describe how specialists curated eukaryotic sequences and their classifications for the Protist Ribosomal Reference database ([PR²](https://pr2-database.org/)). An environmental lineage can have a place in this classification long before a cultured representative has a species name.

Fungal surveys often use the internal transcribed spacer (ITS), a region between ribosomal RNA genes. In [UNITE](https://unite.ut.ee/), a group of related sequences can be cited as a *species hypothesis* even when it lacks a formal name. [Nilsson et al. (2019)](#ref-nilsson-2019) explain how such groups make it possible to refer to the same unnamed diversity in different studies. The identifier, its version and the grouping threshold tell us which hypothesis was used.

A lake survey could therefore report a lineage in PR² and a fungal species hypothesis in UNITE without establishing whether the two observations refer to the same organism. Matching them requires evidence that connects the markers, such as a reference genome containing both. A shared habitat alone supplies no such connection.
## Domains within proteins
The same problem arises at a different scale within a protein. An individual domain may share a history with a segment of another protein although the rest of the two proteins has different origins. Repeating a domain within one protein adds another domain occurrence but leaves the count of coding loci unchanged.

[Pfam](https://www.ebi.ac.uk/interpro/entry/pfam/) represents many domain families by a curated alignment and a profile hidden Markov model. The model describes which residues are common at corresponding positions and where insertions and deletions tend to occur. [Mistry et al. (2021)](#ref-mistry-2021) describe the construction of the database. [InterPro](https://www.ebi.ac.uk/interpro/) integrates signatures from Pfam and other member databases ([Paysan-Lafosse et al., 2023](#ref-paysan-lafosse-2023)). Several overlapping signatures may describe the same domain.

A catalogue of domain occurrences therefore needs both the identifier of the protein and the interval covered by each match. Retaining the order of the intervals lets us ask whether two proteins share a complete arrangement of domains or only a common segment. A single label for the whole protein cannot recover that distinction.
## From a family to a function
Consider two proteins with the same domain at one end and unrelated domains at the other. A profile search with HMMER can recognise the shared region ([Eddy, 2011](#ref-eddy-2011)). A classification based on similarity over most of the length of the protein may place them in different families. Both observations can be accurate.

A functional annotation introduces another relationship. The [Gene Ontology](https://geneontology.org/) distinguishes the molecular activity of a gene product from the biological processes in which it participates ([Ashburner et al., 2000](#ref-ashburner-2000)). A sequence match may support an inference about a shared activity while leaving the process uncertain. The evidence attached to the annotation tells us whether the activity was measured for this protein or inferred from other observations.

For the lake surveys, the distribution of a marker, a protein domain and an annotated activity would thus give three different maps. To compare the maps we need to know which observations can be traced to the same sample, which to the same genome and which to the same physical copy of a gene.
## References
<a id="ref-ashburner-2000"></a>Ashburner et al. (2000). Gene ontology: tool for the unification of biology. *Nature Genetics 25, 25–29*. [doi:10.1038/75556](https://doi.org/10.1038/75556)

<a id="ref-deoliveiramartins-2020"></a>de Oliveira Martins, L., Page, A. J., Mather, A. E. and Charles, I. G. (2020). Taxonomic resolution of the ribosomal RNA operon in bacteria: implications for its use with long-read sequencing. *NAR Genomics and Bioinformatics 2, lqz016*. [doi:10.1093/nargab/lqz016](https://doi.org/10.1093/nargab/lqz016)

<a id="ref-eddy-2011"></a>Eddy, S. R. (2011). Accelerated profile HMM searches. *PLOS Computational Biology 7, e1002195*. [doi:10.1371/journal.pcbi.1002195](https://doi.org/10.1371/journal.pcbi.1002195)

<a id="ref-guillou-2013"></a>Guillou et al. (2013). The Protist Ribosomal Reference database (PR2): a catalog of unicellular eukaryote small sub-unit rRNA sequences with curated taxonomy. *Nucleic Acids Research 41, D597–D604*. [doi:10.1093/nar/gks1160](https://doi.org/10.1093/nar/gks1160)

<a id="ref-mistry-2021"></a>Mistry et al. (2021). Pfam: the protein families database in 2021. *Nucleic Acids Research 49, D412–D419*. [doi:10.1093/nar/gkaa913](https://doi.org/10.1093/nar/gkaa913)

<a id="ref-nilsson-2019"></a>Nilsson et al. (2019). The UNITE database for molecular identification of fungi: handling dark taxa and parallel taxonomic classifications. *Nucleic Acids Research 47, D259–D264*. [doi:10.1093/nar/gky1022](https://doi.org/10.1093/nar/gky1022)

<a id="ref-paysan-lafosse-2023"></a>Paysan-Lafosse et al. (2023). InterPro in 2022. *Nucleic Acids Research 51, D418–D427*. [doi:10.1093/nar/gkac993](https://doi.org/10.1093/nar/gkac993)

<a id="ref-quast-2013"></a>Quast et al. (2013). The SILVA ribosomal RNA gene database project: improved data processing and web-based tools. *Nucleic Acids Research 41, D590–D596*. [doi:10.1093/nar/gks1219](https://doi.org/10.1093/nar/gks1219)

<a id="ref-wang-2007"></a>Wang et al. (2007). Naive Bayesian classifier for rapid assignment of rRNA sequences into the new bacterial taxonomy. *Applied and Environmental Microbiology 73, 5261–5267*. [doi:10.1128/AEM.00062-07](https://doi.org/10.1128/AEM.00062-07)
