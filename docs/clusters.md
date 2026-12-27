# Biosynthetic gene clusters
What can we learn about a gene from its neighbours? We assign genes to a *gene family* on the basis of common ancestry, wherever they occur in the genome. In a *biosynthetic gene cluster* (BGC), neighbouring genes contribute to the production of a metabolite. Those genes may belong to several unrelated families. We can also group similar clusters from the same genome or from different genomes into a *gene cluster family* (GCF).

Suppose that for every gene family we are studying, two isolates have the same sequences in the same numbers. Consider one gene with two identical copies in each isolate. In the first isolate, one copy lies in a region predicted to contain a biosynthetic cluster. In the second isolate, neither copy lies in such a region. We would miss this difference if we compared only the gene families present in the two isolates.

Even within the first isolate we would have a problem if we identified genes solely by the proteins they encode. Both copies encode the same protein. To say which copy lies in the predicted region we have to identify its position in the genome, or *locus*.

Once we can locate the genes, a second question arises. What evidence connects a particular group of neighbouring genes to the production of a compound? To interpret the entries in a public collection, we must distinguish a prediction about a stretch of DNA from a published observation about a product of the organism.
## Predicted regions and curated clusters
Researchers can look up existing predictions for microbial genomes in the [antiSMASH database](https://antismash-db.secondarymetabolites.org/) ([Blin et al., 2026](#ref-blin-2026)). In IMG-ABC ([Palaniappan et al., 2020](#ref-palaniappan-2020)), they can consult both predictions and experimentally characterised clusters for genomes in the Integrated Microbial Genomes (IMG) collection.

Some of these assemblies also occur in AllTheBacteria (ATB). For the same assembly, researchers may report different boundaries for a cluster even when they agree on its approximate location. An assembly often consists of several stretches of contiguous sequence, or *contigs*. If a predicted region extends to the end of a contig, we may have only part of the cluster. We might even count two predicted regions for one cluster split between two contigs.

A gene may lie within the boundaries of a predicted region even if its product plays no part in the synthesis of the compound. For each locus we therefore need to distinguish physical overlap from evidence of a role in biosynthesis. For example, the curators of the Minimum Information about a Biosynthetic Gene Cluster (MIBiG) repository link particular clusters to products reported in the literature. We cannot assume that another isolate with a similar region produces the same compound.
## Gene cluster families
To compile [BiG-FAM](https://bigfam.bioinformatics.nl/), the authors used BiG-SLiCE to group predicted regions from the genomes of isolates and from genomes reconstructed from metagenomes ([Kautsar et al., 2021a](#ref-kautsar-2021)). The developers of BiG-SLiCE ([Kautsar et al., 2021b](#ref-kautsar-2021b)) compared more than a million clusters on the basis of the protein domains encoded in each cluster.

[Navarro-Muñoz et al. (2020)](#ref-navarro-munoz-2020) used BiG-SCAPE to draw a network in which they connected similar clusters. They then used CORASON to examine evolutionary relationships within groups of clusters. Two clusters may be similar overall even when we infer different histories for individual genes in their gene trees.

Two regions may have many protein domains in common even though the genes occur in a different order. Whether we put the regions in the same family depends on how much weight we give to gene order and how much similarity we require. For each GCF identifier assigned with BiG-SCAPE 2.0 or BiG-SLiCE 2.0 ([2026](#ref-big-scape20-2026)), we would record the collection of regions compared, the method and the criterion for membership. If we classified the same region twice, we would still count it only once.

The conditions for downloading and reusing the antiSMASH database, IMG-ABC or BiG-FAM in bulk remain unclear.
## GECCO predictions
The [ATB team](https://github.com/AllTheBacteria/ATB_website/blob/fbafcd83708512df6c1d778021ec02a3d6c11bf7/src/content/docs/docs/bgcs.md#gecco) used GECCO 0.9.8 to predict biosynthetic gene clusters in assemblies from releases r0.2 and 2024-08. In their documentation they describe the files listed for bulk download on the Open Science Framework ([OSF](https://osf.io/cufb2/)). These include summaries of predicted regions (`clusters.tsv`), GenBank records and a table indicating whether each assembly was processed successfully. According to the authors, users can obtain the same observations either in a combined download or in separate files for r0.2 and the August 2024 increment. Access to these files and the terms for their reuse remain unconfirmed.

The ATB team report `PASS` for every sample in the two batches. For GECCO, `PASS` means that processing was successful. The team assessed assembly quality and the success of annotation with Bakta separately.

Suppose we wanted to estimate the proportion of assemblies for which at least one cluster was predicted. We would count an assembly as having zero predictions if processing succeeded and there were no rows for it in the complete table of regions. For the May 2025 increment, however, there are no GECCO results in the [ATB status table](https://github.com/AllTheBacteria/ATB_website/blob/fbafcd83708512df6c1d778021ec02a3d6c11bf7/src/content/docs/docs/overview.md#bacteria). We would underestimate the proportion among processed assemblies if we included those additional assemblies in the denominator and counted them as having no predictions.

[Carroll et al. (2021, preprint)](#ref-carroll-2021) describe GECCO. The [developers](https://github.com/zellerlab/GECCO/blob/574d49f2bf5ee1f5d4a87ce10d16727665664769/README.md#L76-L80) used 364 records from MIBiG 2.0 to choose the default threshold for reporting a prediction. If we used those same records to assess agreement with MIBiG, we could not regard the comparison as an independent test.
## MIBiG and compound activity
[Medema et al. (2015)](#ref-medema-2015) proposed the MIBiG standard. In the [MIBiG repository](https://mibig.secondarymetabolites.org/), curators link a characterised cluster in a particular organism to the products reported in the literature. A single cluster can be associated with several products, all listed under the same accession. To count the associations we need to distinguish each pairing of a cluster and a product.

By the time [Avalon et al. (2026)](#ref-avalon-2026) published their account, reviewers had validated 158 new entries and revisions to 149 existing entries. If we add the counts in their Figure 4, we obtain **3,173 active entries**, of which **1,458** had a record of biological activity. The authors reported activity data for **2,215** compounds.

To calculate the proportion of entries with recorded activity, we must count entries in both the numerator and the denominator. Using the larger number of compounds in the numerator would inflate the estimate. For entries without a record of activity, the outcome is unknown.

For each assay in MIBiG 5.0, curators can identify the test system and the publication. They can also record the measured value and its units, the uncertainty and the number of replicates.

Which organism was tested? The organism that produced the compound may differ from the one exposed to it in an assay. For instance, the CABBAGE consortium collected records of the susceptibility of isolates to particular compounds. Even if we find the same compound in MIBiG, the susceptibility measurement still refers to the isolate tested. If the producer was a different organism, we still do not know how susceptible it was.

For some products, curators supply an identifier in the [Natural Products Atlas](https://www.npatlas.org/), a collection of microbial compounds described by [Poynton et al. (2025)](#ref-poynton-2025). With the identifier and the original product name we can find reports about the same compound even when the authors used different names. Two assays on the same compound are still separate observations.

Avalon and colleagues report free online access to MIBiG and announce [bulk downloads](https://dl.secondarymetabolites.org/mibig/). The availability and licence of the 5.0 files and the terms for downloading the Atlas in bulk remain uncertain.
### MITE cross-references
[Rutz et al. (2026)](#ref-rutz-2026) describe the Minimum Information about a Tailoring Enzyme (MITE) database. Each MITE entry concerns an enzyme. Where a curator has associated that enzyme with a biosynthetic cluster, the MIBiG accession identifies the cluster. We may therefore find the same cluster under several MITE accessions, each with its own references to the literature.

The authors publish [bulk records and metadata under CC0](https://github.com/mite-standard/mite_data/tree/5efda2149582c700da6ce68b05282c428bbb7018), without requiring registration. How many enzyme–cluster associations have been reported? We need to count distinct pairs of enzyme and cluster accessions. A curator may cite several publications for a single pair, and the same paper may be cited for several pairs.

The authors specify MIBiG 4.0.1 in the [reference declaration](https://github.com/mite-standard/mite_data/blob/5efda2149582c700da6ce68b05282c428bbb7018/mite_data/mibig/metadata.json) for that edition of MITE. What proportion of a newer release of MIBiG is represented in MITE? Before estimating that proportion, we would need to trace the accessions from one release to the other and account for entries that had been withdrawn or revised.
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
