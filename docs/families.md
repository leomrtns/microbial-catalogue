# Gene families and orthology
What do we mean when we say that two microorganisms have the same gene? We might have found exactly the same DNA sequence in both. Or we might be comparing two different sequences that we believe descend from a gene in a common ancestor. Identifying those descendants becomes more difficult if the ancestor already had several similar copies.

Part II concerns the choice of genes in comparative genomics. We begin with the evidence for grouping genes into families. In a comparison of whole genomes, we can ask how many members of a family each genome contains and where they occur. To infer relationships among species from these genes we need to understand how the different copies arose.

Two genomes can have exactly the same gene families and still differ in the number of genes. Consider two bacteria, each with a single chromosome. Suppose we find two copies of a gene in one genome and a single copy in the other. In a table of presence and absence, also called a binary matrix, we would enter a 1 for each genome. In a table of copy numbers the entries would be 2 and 1.

Even then we cannot say whether the two copies on the first chromosome encode the same protein. We would need to identify the amino acid sequence encoded at each position, or *locus*, on the chromosome.

How do we decide which genes belong to the same family? We can group genes by the similarity of their sequences. Alternatively, we can define a family as the descendants of a particular ancestral gene.

For any pair of genes in such a family we can ask what event separated their lineages. If the two lineages diverged when an ancestral species split, we call the genes *orthologues*. If they diverged when a gene was duplicated, we call them *paralogues*. We cannot identify that event simply by setting a threshold for the similarity of two proteins.
## Why the choice of sequences matters
Imagine that we include a sequence in a family only if it aligns well with a particular reference sequence. We then find that the sequences in the family fit a model of common descent well. How much of this apparent support for common ancestry can we attribute to the way we selected the sequences?

[de Oliveira Martins and Posada (2014)](#ref-deoliveiramartins-2014) discuss how the choice and alignment of sequences affect tests of universal common ancestry. We face a narrower question here. How many distant relatives might we miss by selecting the members of a family on the basis of similarity? We cannot tell from the selected sequences alone. We need to be able to examine the candidates we excluded as well as those we retained.
### UniRef, UniProtKB and UniParc
The [UniProt Consortium (2025)](#ref-theuniprotconsorti-2025) maintains several collections. In [UniProtKB](https://www.uniprot.org/uniprotkb/) we can consult the annotations for a protein. In [UniParc](https://www.uniprot.org/uniparc/) we can look up a distinct amino acid sequence, and in [UniRef](https://www.uniprot.org/uniref/) we can find clusters of similar sequences.

The consortium provides [bulk downloads](https://www.uniprot.org/help/downloads) of UniRef representatives in FASTA format and lists of cluster members in XML format. You can also obtain the data in [RDF format](https://github.com/awslabs/open-data-registry/blob/9e80aa3440d30163bb45dbfe3c39042e8eb22fdc/datasets/uniprot.yaml). The consortium distributes UniProt data under [CC BY 4.0](https://www.uniprot.org/help/license).

Can we assume that all the sequences in a UniRef100 cluster are identical? As [Suzek et al. (2015)](#ref-suzek-2015) explain, the authors grouped identical sequences together with certain shorter fragments. For UniRef50, they assessed sequence identity and overlap relative to one sequence in the cluster, called the *seed*. Two members can each meet the criterion relative to the seed yet share less than 50% identity with each other.

When comparing assignments from different sources we would record which release of UniRef each group of researchers used. If the curators changed the representative sequence between releases, the name of the cluster may also have changed.
### What Bakta records
The AllTheBacteria (ATB) team used Bakta, described by [Schwengers et al. (2021)](#ref-schwengers-2021), to annotate their assemblies. In the [Bakta database](https://github.com/oschwengers/bakta#database) we can distinguish records for identical proteins from those for broader groups of similar proteins. The authors use PSC for groups of similar protein sequences associated with UniRef90. At a broader level they combine several such groups into a cluster associated with UniRef50, which they label PSCC. The level of detail differs between the [full and light databases](https://doi.org/10.5281/zenodo.14916843). The terms for redistributing the combined annotations remain uncertain.

A cluster assignment in a Bakta annotation may be based on sequence similarity. A researcher studying the history of a family might separate the descendants of an ancient duplication even if their sequences still resemble one another. With both assignments recorded for each locus we can identify the genes for which the classifications differ.

If a UniRef50 reference is missing from a compact ATB file, we cannot tell from that record alone which cluster the authors assigned. Before concluding that the original annotation lacked a reference too, we need to know which fields the authors retained when preparing the smaller file.
## Orthology and the choice of reference genes
A family can include many paralogues even if the two genes we want to compare are orthologues. Which genes we include in a family depends both on the species we compare and on how far back in their history we choose to define the family.
### OMA
The authors of [OMA](https://omabrowser.org/oma/about/) compare genes across a collection of reference proteomes, the sets of proteins encoded by the reference genomes. They predict orthology for pairs of genes and identify groups in which every pair consists of orthologues. They also define *hierarchical orthologous groups*. [Altenhoff et al. (2021)](#ref-altenhoff-2021) describe how to consult these different classifications.

To define a hierarchical group we choose an ancestral species and consider all the descendants of one gene in that species. Suppose the gene was later duplicated. We may find both copies in a present-day genome and assign them to the same group. If we chose a more recent ancestor in which the duplication had already occurred, we would assign those copies to separate groups. The number of families we count therefore depends on which ancestor we choose.

You can download the data in bulk as flat files or query the [OMA Browser](https://omabrowser.org/oma/) from a program. The [terms of use](https://omabrowser.org/oma/terms_of_use/) specify CC BY 4.0 for the data unless otherwise stated.
### eggNOG
In eggNOG v7, [Hernández-Plaza et al. (2026)](#ref-hernandez-plaza-2026) describe orthologous groups at several taxonomic levels and the functions assigned to them. In the [documentation for version 3 of eggNOG-mapper](https://github.com/eggnogdb/eggnog-mapper), the developers report roughly 59 million proteins and a download of about 45 GB for the core data. You can obtain the [core reference files](https://data.cgmlab.org/eggnog-mapper/) in bulk. The terms for redistributing the combined functional classifications remain unclear.
### BUSCO and OrthoDB
How complete is a genome assembly? [Simão et al. (2015)](#ref-simao-2015) proposed looking for genes that usually occur in a single copy in members of the lineage in question. As [Tegenfeldt et al. (2025)](#ref-tegenfeldt-2025) explain, the authors of BUSCO selected these groups of orthologues for the [BUSCO reference sets](https://busco.ezlab.org/busco_userguide.html) from the wider collection in OrthoDB.

The BUSCO team distribute public archives for the different lineages. Permission to redistribute the files needs to be established for each set separately.

A high BUSCO completeness estimate means that we recovered most of the expected markers. The authors deliberately chose families that usually occur in a single copy. If we counted duplications in these families alone, we would underestimate how often genes occur in several copies across the genome.
### PhylomeDB
[Fuentes et al. (2022)](#ref-fuentes-2022) describe how to find alignments and gene trees for individual genes of a particular genome in [PhylomeDB](https://phylomedb.org/). Two trees built around different genes can include many of the same sequences. According to [FAIRsharing](https://fairsharing.org/FAIRsharing.7hxxc4), as recorded in [Bioregistry](https://bioregistry.io/phylomedb), the licence for the downloads is [CC BY-NC-SA 2.0](https://creativecommons.org/licenses/by-nc-sa/2.0/). A researcher compiling a catalogue for unrestricted reuse could cite these trees but could not distribute copies of them on unrestricted terms.
## Published comparisons
[de Oliveira Martins, Mallo and Posada (2016)](#ref-deoliveiramartins-2016) compared gene families from TreeFam ([Schreiber et al., 2014](#ref-schreiber-2014)) represented in at least four of twelve *Drosophila* species. Of the 2,562 families with paralogues, they selected the 43 largest. Each tree had between 102 and 295 tips. With these families the authors found support for the accepted root of the species tree without including an outgroup.

Using the original maximum likelihood trees for 4,591 single-copy families, they recovered the unrooted topology, the branching pattern without a specified root. When interpreting this difference we need to bear in mind that the authors deliberately chose the largest families with paralogues. We cannot assume that they would have obtained the same result from smaller families.

[De Oliveira Martins and Dessimoz (2018)](#ref-deoliveiramartins-2018) compared trees for fungal families from OMA with a fixed set of reference trees. Which reference tree is closest to a gene tree depends on what we measure. For example, we can compare *splits*, the divisions of the tips into two groups that we obtain by cutting a branch. We could rank the reference trees by the number of splits they share with the gene tree. We might rank them differently if we preferred the tree on which we had to infer the fewest gene duplications.
## References
<a id="ref-altenhoff-2021"></a>Altenhoff et al. (2021). [OMA orthology database update]. *Nucleic Acids Research*. [doi:10.1093/nar/gkaa1007](https://doi.org/10.1093/nar/gkaa1007)

<a id="ref-deoliveiramartins-2014"></a>de Oliveira Martins, L. and Posada, D. (2014). Testing for Universal Common Ancestry. *Systematic Biology 63, 838–842*. [doi:10.1093/sysbio/syu041](https://doi.org/10.1093/sysbio/syu041)

<a id="ref-deoliveiramartins-2016"></a>de Oliveira Martins, L., Mallo, D. and Posada, D. (2016). A Bayesian Supertree Model for Genome-Wide Species Tree Reconstruction. *Systematic Biology 65, 397–416*. [doi:10.1093/sysbio/syu082](https://doi.org/10.1093/sysbio/syu082) · [Study notes](https://github.com/leomrtns/guenomu/blob/033bd1c94db14ef17e547c5f4d2ddc9305e919ac/docs/papers/paper001_guenomu.md#empirical-benchmark)

<a id="ref-deoliveiramartins-2018"></a>de Oliveira Martins and Dessimoz (2018). [Gene family distances and the phylogenetic signal of fungal gene trees]. *Evolution 2018, conference poster*. [Source](https://github.com/leomrtns/genefam-dist/blob/a49679cbc10c28843ddb285f3e58caa86466072b/docs/Evolution2018_LeoMartinsPoster.pdf)

<a id="ref-fuentes-2022"></a>Fuentes et al. (2022). [PhylomeDB and genome-wide collections of gene trees]. *Nucleic Acids Research*. [doi:10.1093/nar/gkab966](https://doi.org/10.1093/nar/gkab966)

<a id="ref-hernandez-plaza-2026"></a>Hernández-Plaza et al. (2026). [eggNOG v7.0]. *Nucleic Acids Research*. [doi:10.1093/nar/gkaf1249](https://doi.org/10.1093/nar/gkaf1249)

<a id="ref-schreiber-2014"></a>Schreiber et al. (2014). TreeFam v9: a new website, more species and orthology-on-the-fly. *Nucleic Acids Research*. [doi:10.1093/nar/gkt1055](https://doi.org/10.1093/nar/gkt1055)

<a id="ref-schwengers-2021"></a>Schwengers et al. (2021). Bakta: rapid and standardized annotation of bacterial genomes via alignment-free sequence identification. *Microbial Genomics 7, 000685*. [doi:10.1099/mgen.0.000685](https://doi.org/10.1099/mgen.0.000685)

<a id="ref-simao-2015"></a>Simão et al. (2015). BUSCO: assessing genome assembly and annotation completeness with single-copy orthologs. *Bioinformatics 31, 3210–3212*. [doi:10.1093/bioinformatics/btv351](https://doi.org/10.1093/bioinformatics/btv351)

<a id="ref-suzek-2015"></a>Suzek et al. (2015). UniRef clusters: a comprehensive and scalable alternative for improving sequence similarity searches. *Bioinformatics 31, 926–932*. [doi:10.1093/bioinformatics/btu739](https://doi.org/10.1093/bioinformatics/btu739)

<a id="ref-tegenfeldt-2025"></a>Tegenfeldt et al. (2025). [OrthoDB and orthologous groups at different taxonomic levels]. *Nucleic Acids Research*. [doi:10.1093/nar/gkae987](https://doi.org/10.1093/nar/gkae987)

<a id="ref-theuniprotconsorti-2025"></a>The UniProt Consortium (2025). UniProt: the Universal Protein Knowledgebase in 2025. *Nucleic Acids Research*. [doi:10.1093/nar/gkae1010](https://doi.org/10.1093/nar/gkae1010)
