# Clinical microbiology and surveillance
The [EMBL-EBI Antimicrobial Resistance (AMR) Portal](https://www.ebi.ac.uk/amr) links a subset of AllTheBacteria (ATB) assemblies to clinical observations. To interpret the resulting counts we need to know which study reported each isolate and where its collection date came from. A laboratory can report several measurements for one isolate, and different databases can reproduce a single measurement.
## The EMBL-EBI AMR Portal
The [portal team](https://github.com/EBI-Metagenomics/amr-portal/blob/6e6a639e6e64db66b89ea3a79c258c83c4c89947/portal-static/src/content/about.md) used ATB assemblies for genotyping. The CABBAGE consortium obtained susceptibility records from publications and public collections, including NCBI antibiograms, PubMLST and PATRIC. Where the original source lacked the collection year or country, the researchers sought these attributes in BioSample. A country reported by both the portal and BioSample may therefore have been entered only once. [Dickens et al. (2025, preprint)](#ref-dickens-2025) describe CABBAGE.

Each phenotypic observation concerns one isolate and one antimicrobial. The original laboratory interpretation and a retrospective interpretation can differ even when the measurement is identical. CABBAGE used the [AMR package for R](https://amr-for-r.org/) for some retrospective assignments. [Berends et al. (2022)](#ref-berends-2022) describe the package. Its [reference tables](https://amr-for-r.org/articles/datasets.html) include [taxonomic names](https://github.com/msberends/AMR/blob/main/man/microorganisms.Rd) and [compound identifiers](https://github.com/msberends/AMR/blob/main/man/antimicrobials.Rd), available without charge or registration in formats including Parquet and Excel.

The [three public views](https://github.com/EBI-Metagenomics/amr-portal/blob/6e6a639e6e64db66b89ea3a79c258c83c4c89947/portal-static/src/content/developers.md) cover phenotypes, genotypes and their intersection. The combined view requires agreement on BioSample, assembly and antimicrobial identifiers. One isolate may appear on many rows. The [portal team](https://github.com/EBI-Metagenomics/amr-portal/blob/6e6a639e6e64db66b89ea3a79c258c83c4c89947/portal-static/src/content/methods.md) omit genomes with no reported AMR annotation from the genotype tables. Coverage estimates based on these tables apply to this selected population.

EMBL-EBI offers [bulk releases in Parquet, CSV and DuckDB formats](https://github.com/EBI-Metagenomics/amr-portal/blob/6e6a639e6e64db66b89ea3a79c258c83c4c89947/portal-static/src/content/usage.md) without charge or registration. The [portal’s licensing statement](https://github.com/EBI-Metagenomics/amr-portal/blob/6e6a639e6e64db66b89ea3a79c258c83c4c89947/portal-static/src/content/licensing.md) specifies CC BY 4.0 for the data and Apache 2.0 for the software.

The year in which a laboratory standard was issued can differ from the year in which an isolate was collected. The [definitions of the two fields](inventories.md#country-and-year-in-the-documentation) matter for a comparison across years.
## Names and identifiers
[Vujić et al. (2026, preprint)](#ref-vujic-2026) describe [ARGeement](https://github.com/solymosin/ARGeement), which relates entries across four reference collections. The authors publish identifiers, sequence hashes and relationships. Two curators may use different names for an identical sequence. Keeping both names alongside the hash preserves the disagreement. The [bulk tables](https://doi.org/10.5281/zenodo.24278768) are available without charge or registration under [CC BY 4.0](https://github.com/solymosin/ARGeement/blob/c91621088e03392ace047ca3aa3ebe321be35d18/README.md#licence).

| Collection | Scope and terms |
| --- | --- |
| [CARD](https://card.mcmaster.ca/), [Alcock et al. (2023)](#ref-alcock-2023) | The [Antibiotic Resistance Ontology](https://github.com/arpcard/aro#license) is available in bulk under CC BY 4.0 without charge or registration. Commercial use of the wider collection is restricted. |
| NCBI AMR Reference Gene Catalog, [Feldgarden et al. (2021)](#ref-feldgarden-2021) | Curated reference entries, available in bulk without payment or registration. The [project notice](https://github.com/ncbi/amr#licenses) identifies US government work as public domain. |
| [Center for Genomic Epidemiology](https://bitbucket.org/genomicepidemiology/), [Zankari et al. (2012)](#ref-zankari-2012) | The [ResFinder](https://bitbucket.org/genomicepidemiology/resfinder_db/src/master/README.md), [PointFinder](https://bitbucket.org/genomicepidemiology/pointfinder_db/src/master/README.md) and [DisinFinder](https://bitbucket.org/genomicepidemiology/disinfinder_db/src/master/README.md) repositories document Apache 2.0 terms. Bulk access is free without registration. |
| [BLDB](http://bldb.eu/), [Naas et al. (2017)](#ref-naas-2017) | Nomenclature and bibliography for one enzyme family. Current bulk terms remain unverified. |

The [chAMReDb graph](https://github.com/antunderwood/chamredb/tree/7acabd38fb87497e250be99e830074775060f6c3) retains the descriptions assigned by CARD, NCBI and ResFinder. [hAMRonization](https://github.com/pha4ge/hAMRonization) records the software and database versions in a common reporting format ([Mendes et al., 2024, preprint](#ref-mendes-2024)). Both repositories are public without charge or registration. argNorm ([Ugarcina Perovic et al., 2025](#ref-ugarcinaperovic-2025)) relates names to ontology terms that may describe several distinct proteins.

A compound identifier also occurs in records of experimental activity. In the MIBiG collection of characterised biosynthetic gene clusters, the recorded organism may be the producer of a compound. In a susceptibility record the organism is the one tested. These two observations can refer to different species even when the compound is identical.
## Other observations
[PLSDB](https://ccb-microbe.cs.uni-saarland.de/plsdb2025/) records complete bacterial plasmids and their hosts ([Galata et al., 2019](#ref-galata-2019)). [PlasmidSurfer](https://github.com/SPREAD-Hackathon/PlasmidSurfer/tree/c956a0d4ed040ea5edea87c042c38ae1baa20e28) displays 10,114 of those records. Its graph and metadata are available without charge or registration. PLSDB has distributed bulk tables, but current redistribution terms remain unclear.

[AntibioticDB](https://antibioticdb.com/AdbCompoundsForward) records the development history of antibacterial compounds ([Farrell et al., 2018](#ref-farrell-2018)). [GARDP REVIVE](https://revive.gardp.org/antibioticdb/) describes the same project. Bulk access remains unverified. The identity and terms of the [Microbiome Bioactives portal](https://portal.microbiome-bioactives.org/) remain unresolved.

National statistics describe different populations. The [WHO GLASS](https://www.who.int/initiatives/glass) summaries concern reported infections. [Our World in Data](https://github.com/owid/etl/blob/master/snapshots/antibiotics/2026-06-30/who_glass_by_antibiotic.zip.dvc) retrieved a bulk export in June 2026 covering observations through 2023. [TrACSS](https://new.amrcountryprogress.org/) records national self-assessments and [ANIMUSE](https://amu.woah.org/amu-system-portal/home) summarises antimicrobial use in animals. The 2024 [survey spreadsheet](https://github.com/owid/etl/blob/master/snapshots/antibiotics/2024-10-23/tracss.xlsx.dvc) and [annual CSV summary](https://github.com/owid/etl/blob/master/snapshots/antibiotics/2024-10-23/animuse_year.csv.dvc) are documented under CC BY 4.0.
## Applications to reporting bias and phylogenomics
The catalogue can help distinguish the intensity of clinical reporting from the number of independent isolates represented in a phylogeny. An isolate may have several observations in CABBAGE, each concerning a different antimicrobial. A single report may also appear in several source databases. A comparison of the numbers of reports, distinct isolates and contributing studies for each taxon would help distinguish those effects. Country and year alone could not link an individual isolate to a particular observation in a GLASS summary.

[guenomu](https://github.com/leomrtns/guenomu) estimates a distribution of species trees from published gene trees with known assignments of tips to taxa. Support for the same relationship can then be compared between collections drawn from many independent studies and those dominated by one study. Several measurements of one isolate contribute information about reporting intensity. They provide no additional observations of gene history.

[genefam-dist](https://github.com/leomrtns/genefam-dist) can compare the distances of published trees for the same family to a common set of reference trees. If two reports use different names for the family, ARGeement may clarify which reference entries correspond. Differences in the copies represented or the species sampled could still account for a change in the distances.

We could use ggtree ([Yu et al., 2017](#ref-yu-2017)) to display counts of isolates and contributing studies beside the tips of a published species tree. A clade with many observations from a single study would stand out from one with similar coverage across several studies. A taxon with no linked records would remain visible, without implying that clinical testing had never taken place.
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
