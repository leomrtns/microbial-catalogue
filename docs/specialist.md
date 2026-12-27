# Clinical microbiology and surveillance
How many isolates are represented in a set of clinical records? A laboratory may have reported several measurements for one isolate, and we may find the same measurement in several databases. In clinical surveillance, a change in the number of reports may reflect a change in how often laboratories test an isolate, how they interpret a measurement or how they share their records. To distinguish these possibilities, we need to trace each reported observation back to the isolate and the laboratory that examined it.

In the [EMBL-EBI Antimicrobial Resistance (AMR) Portal](https://www.ebi.ac.uk/amr) we can look up clinical observations for a subset of the genome assemblies in AllTheBacteria (ATB). To count isolates collected in a particular year we need to know which study reported each isolate and how the authors established its collection date.
## The EMBL-EBI AMR Portal
The [portal team](https://github.com/EBI-Metagenomics/amr-portal/blob/6e6a639e6e64db66b89ea3a79c258c83c4c89947/portal-static/src/content/about.md) used the ATB assemblies to characterise the genotypes of the isolates. The CABBAGE consortium collected published measurements of the susceptibility of isolates to antimicrobials. Their sources included research papers and public collections such as NCBI antibiograms, PubMLST and PATRIC. When the year or country of collection was missing from the original source, the researchers looked for it in BioSample. If we find the same country in the portal and in BioSample, both records may therefore derive from a single report. [Dickens et al. (2025, preprint)](#ref-dickens-2025) describe the work of the consortium.

Here the *phenotype* of interest is the susceptibility of a particular isolate to a particular antimicrobial. The laboratory that made the measurement and a researcher interpreting it years later may classify the isolate differently. For some of these retrospective classifications, the consortium used the [AMR package for R](https://amr-for-r.org/), described by [Berends et al. (2022)](#ref-berends-2022). You can download its [reference tables](https://amr-for-r.org/articles/datasets.html), including [taxonomic names](https://github.com/msberends/AMR/blob/main/man/microorganisms.Rd) and [compound identifiers](https://github.com/msberends/AMR/blob/main/man/antimicrobials.Rd), without charge or registration in formats such as Parquet and Excel.

The portal team publish [three views of the data](https://github.com/EBI-Metagenomics/amr-portal/blob/6e6a639e6e64db66b89ea3a79c258c83c4c89947/portal-static/src/content/developers.md). You can look up phenotypes in one and genotypes in another. In the third you can compare the two where the identifiers for the BioSample, the assembly and the antimicrobial all agree. A single isolate can still appear on many rows, for example if the laboratory tested several antimicrobials.

In the genotype tables the [portal team](https://github.com/EBI-Metagenomics/amr-portal/blob/6e6a639e6e64db66b89ea3a79c258c83c4c89947/portal-static/src/content/methods.md) omit genomes for which no AMR annotation was reported. If we estimate the proportion of genomes with a matching phenotype from these tables, our estimate applies only to genomes with a reported AMR annotation.

You can download [bulk releases in Parquet, CSV and DuckDB formats](https://github.com/EBI-Metagenomics/amr-portal/blob/6e6a639e6e64db66b89ea3a79c258c83c4c89947/portal-static/src/content/usage.md) from EMBL-EBI without charge or registration. The [licences for the portal](https://github.com/EBI-Metagenomics/amr-portal/blob/6e6a639e6e64db66b89ea3a79c258c83c4c89947/portal-static/src/content/licensing.md) are CC BY 4.0 for the data and Apache 2.0 for the software.

When comparing isolates collected in different years, distinguish the two dates in the [published table definitions](https://github.com/EBI-Metagenomics/amr-portal/blob/6e6a639e6e64db66b89ea3a79c258c83c4c89947/portal-static/src/content/database-schema.md). The collection date refers to the specimen. The year of the testing standard refers to the criteria used to interpret the measurement. These dates can differ even for a single observation.
## Names and identifiers
Two curators may give different names to the same sequence. [Vujić et al. (2026, preprint)](#ref-vujic-2026) compared entries in four reference collections for [ARGeement](https://github.com/solymosin/ARGeement). They published the identifiers and the relationships between entries, together with a hash for each sequence. A hash is a value calculated from the sequence itself. If we keep the original names alongside matching hashes, we can recognise identical sequences without losing the differences in nomenclature. The authors provide the [bulk tables](https://doi.org/10.5281/zenodo.24278768) without charge or registration under [CC BY 4.0](https://github.com/solymosin/ARGeement/blob/c91621088e03392ace047ca3aa3ebe321be35d18/README.md#licence).

| Collection | Scope and terms |
| --- | --- |
| Comprehensive Antibiotic Resistance Database ([CARD](https://card.mcmaster.ca/)), [Alcock et al. (2023)](#ref-alcock-2023) | You can download the [Antibiotic Resistance Ontology](https://github.com/arpcard/aro#license) in bulk under CC BY 4.0 without charge or registration. Commercial use of the wider collection is restricted. |
| NCBI AMR Reference Gene Catalog, [Feldgarden et al. (2021)](#ref-feldgarden-2021) | The curated reference entries are available in bulk without payment or registration. Under the [project notice](https://github.com/ncbi/amr#licenses), US government work is in the public domain. |
| [Center for Genomic Epidemiology](https://bitbucket.org/genomicepidemiology/), [Zankari et al. (2012)](#ref-zankari-2012) | The authors of [ResFinder](https://bitbucket.org/genomicepidemiology/resfinder_db/src/master/README.md), [PointFinder](https://bitbucket.org/genomicepidemiology/pointfinder_db/src/master/README.md) and [DisinFinder](https://bitbucket.org/genomicepidemiology/disinfinder_db/src/master/README.md) specify Apache 2.0 terms in the repositories. You can download the data in bulk without charge or registration. |
| Beta-Lactamase Database ([BLDB](http://bldb.eu/)), [Naas et al. (2017)](#ref-naas-2017) | Names and literature references for one enzyme family. The terms for bulk access remain uncertain. |

In the [chAMReDb graph](https://github.com/antunderwood/chamredb/tree/7acabd38fb87497e250be99e830074775060f6c3) we can compare the descriptions that the curators of CARD, NCBI and ResFinder assigned to an entry. With [hAMRonization](https://github.com/pha4ge/hAMRonization) we can record software and database versions in a common format ([Mendes et al., 2024, preprint](#ref-mendes-2024)). Both repositories are available without charge or registration.

With argNorm ([Ugarcina Perovic et al., 2025](#ref-ugarcinaperovic-2025)) we can relate a name to a term in an ontology, a vocabulary in which the relationships between terms are defined. Several distinct proteins may fall under the same term. Agreement on a term therefore gives us less precise information than agreement on a sequence.

We can also find the same compound identifier in records of quite different experiments. In MIBiG, a collection of characterised biosynthetic gene clusters, the organism listed may be the one that produced the compound. In a record of susceptibility, the organism is the one that was tested. They can belong to different species.
## Other observations
In [PLSDB](https://ccb-microbe.cs.uni-saarland.de/plsdb2025/) we can look up complete bacterial plasmids and the organisms in which they were found ([Galata et al., 2019](#ref-galata-2019)). The authors of [PlasmidSurfer](https://github.com/SPREAD-Hackathon/PlasmidSurfer/tree/c956a0d4ed040ea5edea87c042c38ae1baa20e28) included 10,114 of those records in their graph. You can obtain the graph and its metadata without charge or registration. The PLSDB team have distributed tables in bulk. The terms for redistributing these tables remain unclear.

To trace the development of an antibacterial compound we can consult [AntibioticDB](https://antibioticdb.com/AdbCompoundsForward) ([Farrell et al., 2018](#ref-farrell-2018)). The account at [GARDP REVIVE](https://revive.gardp.org/antibioticdb/) concerns the same project. Whether AntibioticDB is available for bulk download remains uncertain. It is also unclear who maintains the [Microbiome Bioactives portal](https://portal.microbiome-bioactives.org/) or what terms apply to its contents.

At the national level we need to distinguish reports of infections from assessments of public policy and estimates of antimicrobial use. In the [WHO GLASS](https://www.who.int/initiatives/glass) summaries the observations concern reported infections. [Our World in Data](https://github.com/owid/etl/blob/master/snapshots/antibiotics/2026-06-30/who_glass_by_antibiotic.zip.dvc) retrieved a bulk export in June 2026 with observations up to and including 2023.

Countries report their own progress in addressing antimicrobial resistance in [TrACSS](https://new.amrcountryprogress.org/). In [ANIMUSE](https://amu.woah.org/amu-system-portal/home) we can consult summaries of antimicrobial use in animals. The documented licence for both the 2024 [survey spreadsheet](https://github.com/owid/etl/blob/master/snapshots/antibiotics/2024-10-23/tracss.xlsx.dvc) and the [annual CSV summary](https://github.com/owid/etl/blob/master/snapshots/antibiotics/2024-10-23/animuse_year.csv.dvc) is CC BY 4.0.
## Applications to reporting bias and phylogenomics
Does a species with many clinical reports also have many independent isolates in a phylogeny? In CABBAGE, several observations may refer to a single isolate tested against different antimicrobials. We may also find copies of a single report in different databases. For each taxon we would therefore compare the number of reports with the number of distinct isolates and examine how many studies contributed them. We could not identify an isolate in a GLASS summary from country and year alone.

Suppose we have published gene trees and know which taxon each tip represents. With [guenomu](https://github.com/leomrtns/guenomu) we could estimate a probability distribution over species trees. We could then ask whether we find as much support for a particular relationship among species when most isolates come from one study as when the isolates come from many independent studies. Repeated measurements on one isolate are relevant when we examine how often it was tested. We gain no further independent observations of gene history by counting that isolate again.

For a single gene family, we could use [genefam-dist](https://github.com/leomrtns/genefam-dist) to measure distances from each published tree to the same set of reference trees. If the authors used different names for the family, we could consult ARGeement to see which reference entries correspond. Even if the names agree, the authors may have sampled different species or included different copies of the gene. Either choice could affect the distances we measure.

We could display the number of isolates and the number of contributing studies beside each tip of a published species tree using ggtree ([Yu et al., 2017](#ref-yu-2017)). Two groups of related species might have similar numbers of observations. We could see whether one was sampled in many studies and the other in only one. We would also show taxa for which we could find no matching records. An absence of records would leave open the question of whether anyone had tested those isolates.
## References
<a id="ref-alcock-2023"></a>Alcock et al. (2023). [CARD 2023]. *Nucleic Acids Research*. [doi:10.1093/nar/gkac920](https://doi.org/10.1093/nar/gkac920)

<a id="ref-berends-2022"></a>Berends et al. (2022). [AMR package for R]. *Journal of Statistical Software 104, issue 3*. [doi:10.18637/jss.v104.i03](https://doi.org/10.18637/jss.v104.i03)

<a id="ref-dickens-2025"></a>Dickens et al. (2025). [Linkage of clinical observations to public isolate records]. *bioRxiv, preprint*. [doi:10.1101/2025.11.12.688105](https://doi.org/10.1101/2025.11.12.688105)

<a id="ref-farrell-2018"></a>Farrell et al. (2018). [AntibioticDB]. *Journal of Antimicrobial Chemotherapy*. [doi:10.1093/jac/dky208](https://doi.org/10.1093/jac/dky208)

<a id="ref-feldgarden-2021"></a>Feldgarden et al. (2021). [AMRFinderPlus and the Reference Gene Catalog]. *Scientific Reports*. [doi:10.1038/s41598-021-91456-0](https://doi.org/10.1038/s41598-021-91456-0)

<a id="ref-galata-2019"></a>Galata et al. (2019). PLSDB: a resource of complete bacterial plasmids. *Nucleic Acids Research*. [doi:10.1093/nar/gky1050](https://doi.org/10.1093/nar/gky1050)

<a id="ref-mendes-2024"></a>Mendes et al. (2024). [hAMRonization of software reports]. *bioRxiv, preprint*. [doi:10.1101/2024.03.07.583950](https://doi.org/10.1101/2024.03.07.583950)

<a id="ref-naas-2017"></a>Naas et al. (2017). [Beta-Lactamase DataBase (BLDB)]. *Journal of Enzyme Inhibition and Medicinal Chemistry 32, 917–919*. [doi:10.1080/14756366.2017.1344235](https://doi.org/10.1080/14756366.2017.1344235)

<a id="ref-ugarcinaperovic-2025"></a>Ugarcina Perovic et al. (2025). argNorm: normalization of antibiotic resistance gene annotations to the Antibiotic Resistance Ontology (ARO). *Bioinformatics*. [doi:10.1093/bioinformatics/btaf173](https://doi.org/10.1093/bioinformatics/btaf173)

<a id="ref-vujic-2026"></a>Vujić et al. (2026). [ARGeement reference catalogue]. *bioRxiv, preprint*. [doi:10.64898/2026.11.17.767227](https://doi.org/10.64898/2026.11.17.767227)

<a id="ref-yu-2017"></a>Yu et al. (2017). ggtree: an R package for visualization and annotation of phylogenetic trees with their covariates and other associated data. *Methods in Ecology and Evolution 8, 28–36*. [doi:10.1111/2041-210X.12628](https://doi.org/10.1111/2041-210X.12628)

<a id="ref-zankari-2012"></a>Zankari et al. (2012). Identification of acquired antimicrobial resistance genes. *Journal of Antimicrobial Chemotherapy 67, 2640–2644*. [doi:10.1093/jac/dks261](https://doi.org/10.1093/jac/dks261)
