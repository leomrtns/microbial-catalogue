# Gene families and orthology
A family present twice on one chromosome and once on another contributes one presence to each genome in a binary matrix. A table of counts preserves the difference in copy number. To establish whether the two loci on the first chromosome encode the same protein, we also need a sequence identifier for each occurrence.

A family can be delimited by sequence similarity or by descent from a specified ancestral gene. In the latter case, two copies whose lineages diverged at a speciation are orthologues. Copies whose lineages diverged at a duplication are paralogues. The distinction concerns an event in the history of a pair of genes. A threshold on the similarity of two proteins alone cannot identify that event.
## Why the choice of sequences matters
Suppose a family contains only sequences that aligned convincingly to the same reference. An investigator then finds that these sequences fit a model of common descent well. How much of the apparent support comes from the criterion for admission to the family?

In their discussion of tests of universal common ancestry, [de Oliveira Martins and Posada (2014)](#ref-deoliveiramartins-2014) examine the assumptions that enter through the choice and alignment of sequences. The question here is narrower. A catalogue selected for similarity gives us little information about how many more distant relatives escaped that selection. To assess the effect of a family boundary, we need access to the candidates on both sides of it.
### UniRef, UniProtKB and UniParc
The [UniProt Consortium (2025)](#ref-theuniprotconsorti-2025) maintains [UniProtKB](https://www.uniprot.org/uniprotkb/) for annotated protein records, [UniParc](https://www.uniprot.org/uniparc/) for distinct amino acid sequences and [UniRef](https://www.uniprot.org/uniref/) for clusters of similar sequences. The [bulk downloads](https://www.uniprot.org/help/downloads) include UniRef representatives in FASTA and cluster membership in XML, with [RDF distributions](https://github.com/awslabs/open-data-registry/blob/9e80aa3440d30163bb45dbfe3c39042e8eb22fdc/datasets/uniprot.yaml) also available. UniProt data are available under [CC BY 4.0](https://www.uniprot.org/help/license).

[Suzek et al. (2015)](#ref-suzek-2015) describe two details that affect our definition of identity. UniRef100 groups identical sequences together with certain shorter fragments. For UniRef50 the authors apply identity and overlap criteria relative to a seed. Two members can therefore share less than 50% identity with each other. When comparing family assignments from several sources, we would keep the UniRef release used by each, since a change of representative can change the cluster name.
### What Bakta records
[Schwengers et al. (2021)](#ref-schwengers-2021) describe Bakta, which the AllTheBacteria team used to annotate the assemblies of interest. The [Bakta database](https://github.com/oschwengers/bakta#database) distinguishes identical proteins from progressively broader groups. PSC denotes clusters associated with UniRef90 and PSCC denotes clusters of clusters associated with UniRef50. The [full and light databases](https://doi.org/10.5281/zenodo.14916843) differ in the detail they provide. Redistribution terms for the combined annotations remain unconfirmed.

Bakta can assign a cluster by similarity. For each locus we would keep the reported assignment alongside the family we choose for the catalogue. A missing UniRef50 reference leaves the assignment unresolved. The fields retained in the compact ATB export still need checking against the original annotations.
## Orthology and the choice of reference genes
Two genes can be orthologues with respect to one speciation even if their family contains many paralogues. The set of genes we recover depends on which species we compare and where in the tree we define the ancestral family.
### OMA
[OMA](https://omabrowser.org/oma/about/) describes relationships between genes in a collection of reference proteomes. Its authors distinguish pairwise predictions of orthology, groups of mutually orthologous genes and hierarchical orthologous groups. [Altenhoff et al. (2021)](#ref-altenhoff-2021) describe the database and its interfaces.

Each hierarchical group refers to the descendants of a gene in an ancestral species. A duplication after that ancestor can give rise to several members in the same present-day genome. If we move the reference point towards the tips of the species tree, those copies may fall into separate groups. A count of families defined in this way depends on the ancestral level at which we count them.

The [OMA Browser](https://omabrowser.org/oma/) offers flat files in bulk as well as programmatic access. The [terms of use](https://omabrowser.org/oma/terms_of_use/) specify CC BY 4.0 for data unless otherwise stated.
### eggNOG
[Hernández-Plaza et al. (2026)](#ref-hernandez-plaza-2026) describe eggNOG v7, a collection of orthologous groups at multiple taxonomic levels with functional annotations. The [companion software documentation](https://github.com/eggnogdb/eggnog-mapper) describes roughly 59 million proteins and a core download of about 45 GB for version 3 of eggNOG-mapper. The [core reference files](https://data.cgmlab.org/eggnog-mapper/) are available in bulk. Redistribution terms for the combined functional classifications remain unconfirmed.
### BUSCO and OrthoDB
[Simão et al. (2015)](#ref-simao-2015) proposed assessing completeness with genes that are usually present in a single copy in a given lineage. [Tegenfeldt et al. (2025)](#ref-tegenfeldt-2025) describe the relationship between BUSCO and OrthoDB. OrthoDB covers a wider range of orthologous groups. The [BUSCO reference sets](https://busco.ezlab.org/busco_userguide.html) draw on a deliberate selection from these groups.

BUSCO distributes the lineage sets as public archives. We could not verify redistribution rights for all lineage sets. A high BUSCO completeness estimate indicates good recovery of the expected markers. Gene families selected for their usual occurrence in one copy would give a biased picture of duplication across the genome.
### PhylomeDB
[Fuentes et al. (2022)](#ref-fuentes-2022) describe [PhylomeDB](https://phylomedb.org/), which provides gene trees and alignments centred on the genes of particular genomes. Trees centred on different genes can share many of the same sequences. [FAIRsharing](https://fairsharing.org/FAIRsharing.7hxxc4), as recorded in [Bioregistry](https://bioregistry.io/phylomedb), lists the downloads under [CC BY-NC-SA 2.0](https://creativecommons.org/licenses/by-nc-sa/2.0/). We therefore exclude them from the catalogue.
## Published comparisons
In their empirical comparison, [de Oliveira Martins, Mallo and Posada (2016)](#ref-deoliveiramartins-2016) used TreeFam ([Schreiber et al., 2014](#ref-schreiber-2014)) families represented in at least four of twelve *Drosophila* species. Of 2,562 families with paralogues, they selected the 43 largest, with 102 to 295 tips per tree. These families supported the accepted root without an outgroup. The 4,591 single-copy families recovered the unrooted topology from the original maximum likelihood trees. The deliberate selection of large families matters when interpreting the difference.

[De Oliveira Martins and Dessimoz (2018)](#ref-deoliveiramartins-2018) compared fungal families from OMA with a fixed set of reference trees. A gene tree can be closest to one reference in terms of shared splits and to another in terms of the duplications required to reconcile their histories.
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
