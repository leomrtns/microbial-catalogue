# Marker genes and protein domains
Suppose two teams survey the same lakes. One team identifies a group of microorganisms in every lake. The other reports the same group in only half of them. Could both teams have examined the same samples and still reached these conclusions?

The first team might have included all organisms that share a short stretch of a ribosomal RNA gene. The second might have included only close relatives of organisms for which a reference genome was available. Species that are quite distinct when we compare whole genomes can have identical sequences over that short stretch. The two teams would then have used the same name for groups with different members.

The same problem arises when we use a short region of a protein to infer its function. In one case we want to identify an organism, in the other a molecular activity. To judge how far we can take either inference, we need to know which part of the sequence matched, what else shares that sequence and how the curators of the reference collection classified it.
## What a marker can resolve
We call a region of the genome a *marker* when we use its sequence to identify or compare organisms. Consider the gene for the RNA of the small ribosomal subunit. Some parts of this gene have changed so little over the course of evolution that we can align these regions even across distantly related organisms. Elsewhere in the gene, we can often distinguish close relatives by differences at just a few positions. If a survey covers only part of the gene, we may miss those differences.

In [SILVA](https://www.arb-silva.de/) we can compare aligned ribosomal RNA sequences from bacteria, archaea and eukaryotes, for both the small and the large ribosomal subunit. [Quast et al. (2013)](#ref-quast-2013) describe how they curated the alignments and how they selected the reference collections from the more comprehensive ones. With a broad selection of sequences we can ask how widely a marker occurs across the tree of life. To decide whether we can distinguish named species by that marker, we also need to know how the curators assigned the species names.

For the Ribosomal Database Project, [Wang et al. (2007)](#ref-wang-2007) developed a classifier based on the frequencies of short stretches of nucleotides, often called *words*. They trained it on reference sequences with known taxonomic assignments. How confident we can be about the genus of a new sequence depends in part on which genera were represented during training. Even with a confident assignment to a genus, we may have little idea how many species in that genus share the sequence.
### When a sequence occurs several times
In bacteria, several ribosomal RNA genes are usually transcribed together as an *operon*. A single cell can contain several copies of the operon. If the copies of a marker are identical, we may count several molecules of that marker for every cell. If the copies differ, we may even record several distinct sequences from the same cell.

[de Oliveira Martins et al. (2020)](#ref-deoliveiramartins-2020) examined how well they could distinguish bacterial taxa using longer stretches of the operon. When we compare two surveys, we therefore need to know which part of the gene each team sequenced and how much of that sequence the two surveys have in common.
## Microbial eukaryotes
For many protists we have the small subunit ribosomal RNA sequence and little other genomic information. [Guillou et al. (2013)](#ref-guillou-2013) describe how specialists curated eukaryotic sequences and their classifications for the Protist Ribosomal Reference database ([PR²](https://pr2-database.org/)). A researcher can assign an environmental sequence to a lineage in PR² long before anyone has grown a member of that lineage in culture or given it a species name.

For fungi, researchers often compare the internal transcribed spacer (ITS), a region between ribosomal RNA genes. In [UNITE](https://unite.ut.ee/), they can cite a group of similar sequences as a *species hypothesis*. Even in the absence of a formal species name, researchers in different studies can then refer to the same group ([Nilsson et al., 2019](#ref-nilsson-2019)). To establish which sequences belonged to that group, we need the identifier of the hypothesis, its version and the similarity threshold used to group the sequences.

Suppose the researchers studying the lakes found a match in PR² for a ribosomal RNA sequence and a match in UNITE for an ITS sequence. We cannot conclude from their presence in the same lake that the two markers came from the same organism. For that we would need evidence linking the two markers, such as a reference genome in which both occur.
## Domains within proteins
When comparing two proteins we also need to specify which part of the sequence we are comparing. A *domain* is a part of a protein that forms a distinct structural or functional unit. Two proteins may have inherited one domain from a common ancestor even if the rest of each protein has a different origin. The same domain can occur twice in a single protein. In that case we would count two occurrences of the domain at just one gene locus.

For many domain families, the curators of [Pfam](https://www.ebi.ac.uk/interpro/entry/pfam/) maintain an alignment of known sequences. From this alignment they estimate how often each amino acid occurs at each position and where insertions and deletions tend to occur. They represent these patterns in a statistical model called a *profile hidden Markov model* ([Mistry et al., 2021](#ref-mistry-2021)).

In [InterPro](https://www.ebi.ac.uk/interpro/), curators bring together models and other patterns, collectively called *signatures*, from Pfam and other databases ([Paysan-Lafosse et al., 2023](#ref-paysan-lafosse-2023)). Several signatures can match overlapping parts of a protein because the authors of the different databases have described the same domain.

A family name alone gives little indication of how much of a protein is shared. If each match is reported with the protein identifier and the positions at which the match starts and ends, we can compare the order of the domains in two proteins. Do the domains occur in the same arrangement throughout, or do the proteins share just one segment?
## From a family to a function
Consider two proteins with the same domain at one end and unrelated domains at the other. With HMMER we can compare the amino acid sequences with a profile for the shared domain and find a match in both proteins ([Eddy, 2011](#ref-eddy-2011)). If we required similarity over most of the length of the proteins we might nevertheless assign them to different families.

What can we infer about the function of these proteins? In the [Gene Ontology](https://geneontology.org/), curators distinguish the molecular activity of a gene product from the biological processes in which it participates ([Ashburner et al., 2000](#ref-ashburner-2000)). On the evidence of a shared domain we might infer that both proteins have the same activity, yet know little about the processes in which they take part. For each annotation we can check whether someone measured that activity for the protein in question or inferred it from other observations.

Returning to the lakes, we could map the sites at which the teams found a particular marker, a protein domain or a protein with an annotated activity. The three maps might differ. Even where the sites coincide, did the teams examine the same sample? If so, could they trace the observations to the same genome in that sample, or even to the same copy of the gene?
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
