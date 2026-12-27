# Biosynthetic gene clusters
A gene family groups homologous sequences wherever they occur. A biosynthetic gene cluster (BGC) comprises neighbouring genes that contribute to the production of a metabolite. These genes can belong to several unrelated families. A gene cluster family (GCF) groups similar clusters within or across genomes.

Suppose two isolates agree in sequence and copy number across all the families of interest. In one isolate, one of two identical copies lies in a predicted biosynthetic region. In the other, both copies lie elsewhere. A comparison of family content groups the isolates together, whereas a comparison of physical neighbourhoods distinguishes them. A link from the region to the protein sequence alone would assign both copies in the first isolate to the region. We need the identity of the individual locus.
## Predicted regions and curated clusters
The [antiSMASH database](https://antismash-db.secondarymetabolites.org/) provides precomputed predictions for microbial genomes ([Blin et al., 2026](#ref-blin-2026)). IMG-ABC ([Palaniappan et al., 2020](#ref-palaniappan-2020)) places predictions and experimentally characterised clusters alongside the genomes in IMG. For assemblies shared with AllTheBacteria (ATB), the boundaries reported by different sources may disagree even when they describe the same neighbourhood. A region that reaches a contig end may represent only part of a cluster. Two fragments from a single cluster could then count as two predictions.

For each locus we would record physical overlap with a predicted interval separately from evidence for a biosynthetic role. MIBiG curators link particular clusters to products reported in the literature. Whether another isolate carrying a similar region produces the same compound remains an open question.
## Gene cluster families
[BiG-FAM](https://bigfam.bioinformatics.nl/) groups predicted regions from isolate genomes and metagenome-assembled genomes using BiG-SLiCE ([Kautsar et al., 2021a](#ref-kautsar-2021)). The authors of BiG-SLiCE ([Kautsar et al., 2021b](#ref-kautsar-2021b)) compared the protein domain composition of more than a million clusters. [Navarro-Muñoz et al. (2020)](#ref-navarro-munoz-2020) used BiG-SCAPE to represent similarities among clusters as a network and CORASON to examine evolutionary relationships within groups. The network and the constituent gene trees describe different relationships.

Two regions may share many domains yet differ in the order of their genes. Their grouping depends on the weight given to those differences and on where the authors draw family boundaries. For classifications made with BiG-SCAPE 2.0 or BiG-SLiCE 2.0 ([2026](#ref-big-scape20-2026)) we would keep each GCF identifier with the collection, method and grouping criterion that defined it. Two classifications of one region still describe one observation. Bulk access and reuse terms for the antiSMASH database, IMG-ABC and BiG-FAM remain unverified here.
## GECCO predictions
The [ATB team](https://github.com/AllTheBacteria/ATB_website/blob/fbafcd83708512df6c1d778021ec02a3d6c11bf7/src/content/docs/docs/bgcs.md#gecco) used GECCO 0.9.8 to predict biosynthetic gene clusters across the assemblies in ATB releases r0.2 and 2024-08. They describe bulk downloads of region summaries (`clusters.tsv`), GenBank records and a table of processing outcomes on [OSF](https://osf.io/cufb2/). The combined distribution covers both r0.2 and the August 2024 increment. The separate distributions are an alternative way to obtain the same observations. We could not verify access to these files or their reuse terms.

ATB reports `PASS` for every sample in those two batches. This records successful processing by GECCO, independently of Bakta and the assembly quality criteria. A processed assembly with no rows in the complete region table contributes zero predictions. For the May 2025 increment, the [ATB status table](https://github.com/AllTheBacteria/ATB_website/blob/fbafcd83708512df6c1d778021ec02a3d6c11bf7/src/content/docs/docs/overview.md#bacteria) lists no GECCO results. Including the [additional assemblies](results.md#release-membership) in the denominator would underestimate the proportion of processed assemblies with a prediction.

[Carroll et al. (2021, preprint)](#ref-carroll-2021) describe GECCO. The [developers](https://github.com/zellerlab/GECCO/blob/574d49f2bf5ee1f5d4a87ce10d16727665664769/README.md#L76-L80) used 364 records from MIBiG 2.0 to choose the default decision threshold. Reusing those records to assess agreement with MIBiG would overstate the independence of the comparison.
## MIBiG and compound activity
[Medema et al. (2015)](#ref-medema-2015) proposed the Minimum Information about a Biosynthetic Gene Cluster (MIBiG) standard. In the [MIBiG repository](https://mibig.secondarymetabolites.org/), curators link a characterised cluster in a particular organism to the products reported in the literature. For the catalogue, the useful unit of evidence is the published association between a cluster and a product. A single accession can support several such associations.

[Avalon et al. (2026)](#ref-avalon-2026) report that reviewers had validated 158 new entries and revisions to 149 existing entries by the time of publication. In their Figure 4, the counts across the bars sum to **3,173 active entries**, of which **1,458** had recorded bioactivity. The corresponding count of compounds with activity data was **2,215**. Using the compound count as the numerator would overestimate the proportion of entries with recorded bioactivity. For the remaining entries the outcome is unknown.

MIBiG 5.0 can record the test system and publication for each assay, together with a measured value, unit, uncertainty and number of replicates. The identity of the organism matters twice. One organism produced the compound and a different organism may have been exposed to it. In a comparison with the susceptibility records collated by the CABBAGE consortium, susceptibility belongs to the tested isolate. A link to the same compound in MIBiG gives no susceptibility result for the producer.

For some products, curators supply an identifier in the [Natural Products Atlas](https://www.npatlas.org/), a collection of microbial compounds described by [Poynton et al. (2025)](#ref-poynton-2025). Keeping that identifier alongside the original product name allows disparate reports about the same compound to be read together while preserving the individual assays. Avalon and colleagues report free online access to MIBiG and announce [bulk downloads](https://dl.secondarymetabolites.org/mibig/). We could not verify the availability or licence of the 5.0 files, or the current bulk terms for the Atlas.
### MITE cross-references
[Rutz et al. (2026)](#ref-rutz-2026) describe the Minimum Information about a Tailoring Enzyme (MITE) database. A MITE entry concerns an enzyme, whereas a MIBiG accession identifies the cluster to which a curator has linked it. One cluster can therefore appear under several MITE accessions, each with its own literature references.

The authors publish [bulk records and metadata under CC0](https://github.com/mite-standard/mite_data/tree/5efda2149582c700da6ce68b05282c428bbb7018). These tables are available without registration. The [study of accession pairs](results.md#what-a-link-counts) illustrates how a citation count can differ from a count of associations. The [reference declaration](https://github.com/mite-standard/mite_data/blob/5efda2149582c700da6ce68b05282c428bbb7018/mite_data/mibig/metadata.json) for that edition specifies MIBiG 4.0.1. Measuring coverage of the newer MIBiG collection would require a correspondence between releases, including withdrawn and revised accessions.
## References
<a id="ref-avalon-2026"></a>Avalon et al. (2026). [MIBiG 5.0 and evidence for compound activity]. *Nucleic Acids Research*. [doi:10.1093/nar/gkag1161](https://doi.org/10.1093/nar/gkag1161)

<a id="ref-big-scape20-2026"></a>BiG-SCAPE 2.0 and BiG-SLiCE 2.0: scalable, accurate and interactive sequence clustering of metabolic gene clusters (2026). *Nature Communications*. [doi:10.1038/s41467-026-68733-5](https://doi.org/10.1038/s41467-026-68733-5)

<a id="ref-blin-2026"></a>Blin et al. (2026). [antiSMASH database]. *Nucleic Acids Research*. [doi:10.1093/nar/gkaf1210](https://doi.org/10.1093/nar/gkaf1210)

<a id="ref-carroll-2021"></a>Carroll et al. (2021). [GECCO and biosynthetic region prediction]. *bioRxiv, preprint*. [doi:10.1101/2021.05.03.442509](https://doi.org/10.1101/2021.05.03.442509)

<a id="ref-kautsar-2021"></a>Kautsar et al. (2021a). BiG-FAM: the biosynthetic gene cluster families database. *Nucleic Acids Research*. [doi:10.1093/nar/gkaa812](https://doi.org/10.1093/nar/gkaa812)

<a id="ref-kautsar-2021b"></a>Kautsar et al. (2021b). BiG-SLiCE: A highly scalable tool maps the diversity of 1.2 million biosynthetic gene clusters. *GigaScience*. [doi:10.1093/gigascience/giaa154](https://doi.org/10.1093/gigascience/giaa154)

<a id="ref-medema-2015"></a>Medema et al. (2015). Minimum Information about a Biosynthetic Gene cluster. *Nature Chemical Biology 11, 625–631*. [doi:10.1038/nchembio.1890](https://doi.org/10.1038/nchembio.1890)

<a id="ref-navarro-munoz-2020"></a>Navarro-Muñoz et al. (2020). A computational framework to explore large-scale biosynthetic diversity. *Nature Chemical Biology 16, 60–68*. [doi:10.1038/s41589-019-0400-9](https://doi.org/10.1038/s41589-019-0400-9)

<a id="ref-palaniappan-2020"></a>Palaniappan et al. (2020). IMG-ABC v.5.0: an update to the IMG/Atlas of Biosynthetic Gene Clusters knowledgebase. *Nucleic Acids Research*. [doi:10.1093/nar/gkz932](https://doi.org/10.1093/nar/gkz932)

<a id="ref-poynton-2025"></a>Poynton et al. (2025). [Natural Products Atlas database update]. *Nucleic Acids Research*. [doi:10.1093/nar/gkae1093](https://doi.org/10.1093/nar/gkae1093)

<a id="ref-rutz-2026"></a>Rutz et al. (2026). [Minimum Information about a Tailoring Enzyme (MITE)]. *Nucleic Acids Research*. [doi:10.1093/nar/gkaf969](https://doi.org/10.1093/nar/gkaf969)
