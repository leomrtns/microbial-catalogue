# Genome collections
AllTheBacteria and BakRep each provide annotations for much of the same collection of isolates. The shared assemblies allow a comparison of annotations while the underlying sequence stays fixed.
## AllTheBacteria
[Hunt et al. (2024, preprint)](https://doi.org/10.1101/2024.03.08.584059) describe [AllTheBacteria](https://allthebacteria.org/) (ATB), a collection of bacterial genomes assembled from public Illumina reads of single isolates. ATB includes samples for which researchers deposited reads without ever submitting an assembly.

The two ATB releases for which we have Bakta archives cover **2,440,377 assemblies**. ATB lists 1,932,812 for release 0.2 and 507,565 additional assemblies for the August 2024 increment. We use the [status table of 9 April 2026](https://github.com/AllTheBacteria/ATB_website/blob/fbafcd83708512df6c1d778021ec02a3d6c11bf7/src/content/docs/docs/overview.md), which agrees with the Forde group’s total. The accompanying prose gives one more assembly for the increment.

The [May 2025 increment](catalogue.md#atb-releases-are-additive) adds 322,920 assemblies, bringing the total to 2,763,297. The cited status table lists Bakta annotation for the first two batches only.

The authors annotated these first two batches with Bakta 1.9.4 and its full database 5.1. Their [status tables](https://github.com/AllTheBacteria/ATB_website/blob/fbafcd83708512df6c1d778021ec02a3d6c11bf7/src/content/docs/docs/annotation.md) distinguish successful annotations from failed attempts. When annotation fails, the presence of a family remains unknown.
### Storage and access
In [release 0.2](https://github.com/AllTheBacteria/ATB_website/blob/fbafcd83708512df6c1d778021ec02a3d6c11bf7/src/content/docs/docs/assemblies.md) individually compressed FASTA files occupy about 3.1 TB. In batches of up to approximately 4,000 files compressed together, the same genomes occupy 89 GB. The organisers used species assignments from Sylph to help MiniPhy group similar assemblies. The order within these batches reflects the opportunities for compression and gives only a rough indication of relatedness.

Most of the space we need for ATB is taken up by annotations. ATB reports about 1.3 TB of compressed Bakta JSON for 0.2 and another 0.3 TB for 2024-08, from over 35 TB of raw annotation output.

The [Amazon Web Services registry](https://github.com/awslabs/open-data-registry/blob/9e80aa3440d30163bb45dbfe3c39042e8eb22fdc/datasets/allthebacteria.yaml) lists public assemblies and metadata through August 2024 under the MIT licence. Access requires no AWS account. The listing includes individual assemblies and compressed batches. The [ATB authors](https://github.com/AllTheBacteria/ATB_website/blob/fbafcd83708512df6c1d778021ec02a3d6c11bf7/src/content/docs/docs/faq.md) welcome research and publication with citation. They document bulk annotation archives on the Open Science Framework (OSF), where separate contributions may have different terms. Access to OSF remains unverified here.
### Comparing MiniPhy and PanMAN
In [PanMAN](families.md#panman-and-panmap) the tree itself contributes to compression. [Walia et al. (2026, pp. 447–448)](https://doi.org/10.1038/s41588-025-02478-7) report that MiniPhy-XZ files occupied 4.3 to 20 times as much space as the corresponding PanMAN files for three bacterial collections from RefSeq. Two of these collections illustrate the difficulty of predicting storage requirements for ATB. Each contained 1,000 genomes with a mean pairwise Mash distance of 0.023, yet the PanMAN occupied 101.8 MB for *Escherichia coli* and 200.8 MB for *Klebsiella pneumoniae* (Fig. 3a).

Panmap uses a separate index to place sequencing reads in a PanMAN. [Kramer et al. (2026, preprint, Table 1)](https://www.biorxiv.org/content/10.64898/2026.03.29.711974v2) started with a 5.1 MB PanMAN for 400 *Mycobacterium tuberculosis* genomes. Their index occupied 240 MB after compression and peak memory use during indexing was 17.7 GB. We could retrieve sequences by accession without the Panmap index, although building the PanMAN itself would still require an alignment and a tree.

On a USB hard drive we would compare the space MiniPhy and PanMAN occupy for the same assemblies, including any indices needed for retrieval. We would time two requests for equal numbers of assemblies, one confined to a single ATB batch and the other spread across many batches. The second can involve reading large parts of several compressed streams. The time to recover a family found in many species may therefore depend more on the distribution of its copies across files than on the number of copies.
### Interpreting the metadata
ATB retained the links between samples and runs for its initial batch but lacked the original [European Nucleotide Archive (ENA) snapshot](https://github.com/AllTheBacteria/ATB_website/blob/main/src/content/docs/docs/metadata_sqlite.md). Later exports may omit withdrawn records or contain revised attributes. Even within the August 2024 release, the [flat files and SQLite database](https://github.com/AllTheBacteria/ATB_website/blob/main/src/content/docs/docs/sample_metadata.md) differed in how they treated questionable metadata.

The [ATB browser](https://github.com/AllTheBacteria/ATB_website/blob/fbafcd83708512df6c1d778021ec02a3d6c11bf7/src/content/docs/docs/data_browser.md) displays selected fields from the May 2025 collection. Exports contain at most 10,000 rows. The developers grouped some geographical labels, reporting England and Scotland under the United Kingdom. They also removed placeholder suffixes from the names of genera and species in the Genome Taxonomy Database (GTDB). Counting the displayed names can therefore merge genera that GTDB distinguishes.

The underlying species calls also differ from the August 2024 assignments because ATB applied [stricter criteria](https://github.com/AllTheBacteria/ATB_website/blob/main/src/content/docs/docs/species_id.md) to the combined collection. Some isolates with earlier species assignments are now unclassified.
## Collections derived from ATB
### Forde group metadata
The [December 2026 Forde group release](https://github.com/FordeGenomics/Metadata_AllTheBacteria/tree/0776371a03c1765caaa49e430f58771c755a2732) covers the two batches associated with our Bakta archives. Its two compressed tables describe all 2,440,377 assemblies and the 2,346,079 that passed the ATB quality criteria, respectively. Each record includes the genome identifier, species, collection year, country, multilocus sequence type and a quality flag.

The authors used the ENA snapshot of 1 August 2024 and recovered information for another 1,563 genomes from an earlier export. Their [curation notes](https://github.com/FordeGenomics/Metadata_AllTheBacteria/blob/0776371a03c1765caaa49e430f58771c755a2732/202408/atb_metadata.ipynb) explain how they treated ambiguous dates and locations. The curated export retains the year and country. The original ENA records give the submitted values, which can include the day and a more precise locality.

We obtained the complete table without registration and [counted the rows with a country and a year](databases.md#country-and-collection-year-in-atb). The authors request citation of ATB. Redistribution terms for the curated tables remain unspecified.
### WhatsGNU-ATB
The [WhatsGNU-ATB collection](https://github.com/AllTheBacteria/ATB_website/blob/fbafcd83708512df6c1d778021ec02a3d6c11bf7/src/content/docs/docs/whatsgnu_panallelome.md) already separates the record of where a protein occurs from the sequence itself. The authors provide a database of exact protein matches by genome and a separate table relating hashes to amino acid sequences. They describe bulk access on OSF without an account. The GPLv3 licence applies to their [software](https://github.com/microbialARC/WhatsGNU-ATB). Terms for redistribution of the database remain unclear.

The authors obtained protein records for **2,438,285 genomes** from the two batches. Their [account of the exclusions](https://github.com/AllTheBacteria/AllTheBacteria/blob/d6fc56cc2c20a7e18268806d1ac5ec58dcafc9d1/reproducibility/All-samples/whatsgnu-panallelome/README.md) explains the difference of 2,092 from the assembly total. For 2,089 genomes the Bakta results were unavailable. Two more had incomplete JSON and one had no entry in the status table. These counts describe the material available to the WhatsGNU team at the time.

[Moustafa and Planet (2020)](https://doi.org/10.1186/s13059-020-01965-w) introduced WhatsGNU to assess protein novelty. In the ATB implementation the score for a protein allele counts genomes in which that amino acid sequence occurs. An identical second copy leaves the score unchanged. A single amino acid substitution gives a different allele even if both proteins belong to the same family. For a catalogue that retains paralogues, we also need a record of each locus. This distinction matters even for genomes with identical sets of protein alleles, since their copy numbers and coding DNA can differ.
### GECCO predictions
The [ATB team](https://github.com/AllTheBacteria/ATB_website/blob/fbafcd83708512df6c1d778021ec02a3d6c11bf7/src/content/docs/docs/bgcs.md#gecco) used GECCO 0.9.8 to predict [biosynthetic gene clusters](families.md#biosynthetic-gene-clusters) across the same **2,440,377 assemblies** covered by our two Bakta archives. They describe bulk downloads of region summaries (`clusters.tsv`), GenBank records and a table of processing outcomes on [OSF](https://osf.io/cufb2/). The combined distribution covers both r0.2 and the August 2024 increment. The separate distributions are an alternative way to obtain the same observations. We could not verify access to these files or their reuse terms.

ATB reports `PASS` for every sample in those two batches. This records successful processing by GECCO, independently of Bakta and the assembly quality criteria. A processed assembly with no rows in the complete region table contributes zero predictions. For the May 2025 increment, the [ATB status table](https://github.com/AllTheBacteria/ATB_website/blob/fbafcd83708512df6c1d778021ec02a3d6c11bf7/src/content/docs/docs/overview.md#bacteria) lists no GECCO results. Including those 322,920 assemblies in the denominator would underestimate the proportion of processed assemblies with a prediction.

[Carroll et al. (2021, preprint)](https://doi.org/10.1101/2021.05.03.442509) describe GECCO. The [developers](https://github.com/zellerlab/GECCO/blob/574d49f2bf5ee1f5d4a87ce10d16727665664769/README.md#L76-L80) used 364 records from MIBiG 2.0 to choose the default decision threshold. Reusing those records to assess agreement with [MIBiG](specialist.md#mibig-and-compound-activity) would overstate the independence of the comparison.
### The ATB tree
The [2026 documentation of the ATB phylogeny](https://github.com/AllTheBacteria/ATB_website/blob/fbafcd83708512df6c1d778021ec02a3d6c11bf7/src/content/docs/docs/phylogeny.md) describes a tree of **2,399,238 samples** from the August 2024 collection. The authors included samples outside the high-quality subset. Their total is 41,139 below the assembly count. The documentation does not account for that difference. The number of tips, the number of assemblies with protein records and the number with a recorded country and year refer to different sets of observations.

The authors report 21,593 groups in the construction of the tree. They assigned GTDB labels to whole groups, so agreement among the labels of neighbouring tips can reflect a shared assignment. The tree and its taxonomic table are listed on OSF. The authors also provide a [public view in Taxonium](https://www.taxonium.org/atb). [Sanderson (2022)](https://doi.org/10.7554/eLife.82392) describes how to explore trees of this size interactively. The public display is useful for judging the concentration of samples in particular clades. We found no separate redistribution licence for the tree.
### Representation of surveillance studies
In 2026 the ATB authors published [counts by study purpose](https://github.com/AllTheBacteria/atb-paper/tree/98181f8429bddbb1bf98d3a70c1ce8651633f869/figure1) in a public repository under the [MIT licence](https://github.com/AllTheBacteria/atb-paper/blob/98181f8429bddbb1bf98d3a70c1ce8651633f869/LICENSE). We summed the [three columns of counts](sources.md#published-summary) across the 20 species shown in their Figure 1. Of 2,081,918 observations, 974,978 were labelled surveillance, 589,437 research and 517,503 unknown.

A single species accounts for 524,795 of the surveillance observations (53.83%). Its gene frequencies would therefore weigh heavily in a pooled estimate for these 20 species. The published counts describe groups of isolates. Linking individual ATB records to clinical observations requires separate information, as illustrated by [CABBAGE](specialist.md).
## BakRep and the original 661k
[Fenske et al. (2024)](https://doi.org/10.1099/mgen.0.001305) built [BakRep](https://bakrep.computational.bio/) around the 661,405 assemblies of [Blackwell et al. (2021)](https://doi.org/10.1371/journal.pbio.3001421). Of these, [ATB included 661,384](https://github.com/AllTheBacteria/ATB_website/blob/main/src/content/docs/docs/release_history.md) in release 0.2. Adding the published BakRep cohort to ATB as new isolates would count much of that collection twice.

The [BakRep authors](https://github.com/ag-computational-bio/bakrep-web/blob/90548e53612b8443c4419fdef0643c6859ee725b/src/views/AboutView.vue) used Bakta 1.7.0 with database 5.0 and GTDB-Tk with release R207. They list a [complete tabular export](https://github.com/ag-computational-bio/bakrep-web/blob/90548e53612b8443c4419fdef0643c6859ee725b/src/views/DownloadView.vue) and [batch access](https://github.com/ag-computational-bio/bakrep-cli) to annotations and quality reports. The licence for the records and availability without registration remain unconfirmed.
## Samples, runs and assemblies
The European Nucleotide Archive, the Sequence Read Archive (SRA) at NCBI and the DNA Data Bank of Japan [exchange public records](https://pmc.ncbi.nlm.nih.gov/articles/PMC3013647/). An accession can occur in all three. A [BioSample record](https://doi.org/10.1093/nar/gkr1163) describes submitted material and may be associated with several experiments, each with several runs. ATB can associate more than one run with a single assembly.

The [SRA registry](https://github.com/awslabs/open-data-registry/blob/9e80aa3440d30163bb45dbfe3c39042e8eb22fdc/datasets/ncbi-sra.yaml) lists public bulk metadata updated daily under NCBI and NIH policies. A recent copy can differ from the [ENA snapshots used in ATB](download.md). For geographical comparisons we need the location and date of specimen collection. The submitting institution and the date of sequencing refer to later events that may have occurred elsewhere.
## GenBank and RefSeq
[GenBank](https://www.ncbi.nlm.nih.gov/genbank/) preserves submissions. [RefSeq](https://doi.org/10.1093/nar/gkv1189) contains reference records maintained by the US National Center for Biotechnology Information (NCBI). A GenBank assembly accession beginning with `GCA_` and a paired RefSeq accession beginning with `GCF_` can refer to the same isolate. ATB may have assembled that isolate independently from the original reads. The assembly identifier and version distinguish the records.

[O’Leary et al. (2024)](https://doi.org/10.1038/s41597-024-03571-y) describe [NCBI Datasets](https://github.com/ncbi/datasets). Public assembly packages are available in bulk without registration and include metadata in JSON Lines format. The [NCBI data policy](https://www.ncbi.nlm.nih.gov/home/about/policies/) notes that third parties may hold rights in submitted material.
## Genome Taxonomy Database
[Parks et al.](https://doi.org/10.1093/nar/gkab776) describe how the Genome Taxonomy Database (GTDB) relates species clusters to a genome phylogeny. [Release R232, dated 15 April 2026](https://github.com/Ecogenomics/gtdb.ecogenomic.org/blob/a5b8555d9ee18ca1ef621df160a3ff94b210befc/pages/stats/r232.vue), included 878,998 bacterial genomes assigned to 189,801 species clusters. Another 22,343 genomes were archaeal. The bacterial total includes genomes assembled from metagenomes and genomes from single cells as well as isolates.

The representative tree describes the spread of species clusters across the phylogeny. The full classification retains the assignments for other members of each cluster, which matter when we want to describe variation within a species.

GTDB offers [bulk releases](https://gtdb.ecogenomic.org/downloads) of the taxonomy, trees and genome metadata through [public mirrors](https://github.com/Ecogenomics/gtdb.ecogenomic.org/blob/a5b8555d9ee18ca1ef621df160a3ff94b210befc/pages/downloads.vue) without registration. Its [licensing statement](https://github.com/Ecogenomics/gtdb.ecogenomic.org/blob/a5b8555d9ee18ca1ef621df160a3ff94b210befc/pages/licenses.vue) specifies CC BY-SA 4.0 for the database and GPLv3 for GTDB-Tk.
The [MultiTax table](https://github.com/pirovc/multitax/tree/5abbccd81a7b3f2d53e54999e28e7e438ca14e73/data/gtdb) pairs each GTDB lineage with an NCBI taxon identifier and indicates which genome represents the species. Our [local copy of R232](results.md#linked-metadata) retains all four fields. MultiTax removes the database prefix and version from the assembly accession. Matching a record to an ATB sample would require a separate accession mapping.
### Taxa represented only by environmental genomes
![Proportion of taxa at each rank in GTDB R232 represented only by isolates, only by environmental genomes, or by both](figures/gtdb-r232-genome-category-per-rank.svg)

*Sources of genomes in GTDB R232.* The GTDB team counts taxa at each rank, including both bacteria and archaea. Environmental genomes here comprise MAGs and single-amplified genomes. [Original figure and definitions](https://github.com/Ecogenomics/gtdb.ecogenomic.org/blob/a5b8555d9ee18ca1ef621df160a3ff94b210befc/pages/stats/r232.vue), GTDB, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), unchanged.

Roughly half the genomes are isolates (right), yet about four fifths of species clusters contain only environmental genomes (left). A few species contribute many isolates. Including every available strain of those species would still leave much of the taxonomic diversity in GTDB unrepresented.
## Strains and their names
A strain deposited in several culture collections acquires several numbers. In a geographical study, those deposits can all refer to a single isolation event.
### StrainInfo
[Lissin et al. (2025)](https://doi.org/10.1093/database/baaf059) describe how StrainInfo relates different designations of the same strain. A persistent identifier and DOI link the deposits in the [Human Intestinal Bacteria Collection](gut.md), for example. The German Collection of Microorganisms and Cell Cultures (DSMZ) retains [earlier versions of each record](https://github.com/LeibnizDSMZ/StrainInfo/blob/124a7189defff86671d3bdc2e3ebe52f0ee501e5/strinf/frontend/src/md/about/info.mdx).

DSMZ publishes strain data under [CC BY 4.0](https://github.com/LeibnizDSMZ/StrainInfo/blob/124a7189defff86671d3bdc2e3ebe52f0ee501e5/strinf/frontend/src/ts/constants/page/copy.ts) with individual archives. Availability of a bulk export remains unclear. The [contributing services](https://github.com/LeibnizDSMZ/StrainInfo/blob/124a7189defff86671d3bdc2e3ebe52f0ee501e5/strinf/frontend/src/md/about/services.mdx) include BacDive and LPSN. Agreement among the three about a collection number can have a single source.
### BacDive
Curators of the Bacterial Diversity Metadatabase ([BacDive](https://doi.org/10.1093/nar/gkab961)) collect phenotypic and environmental information from culture collections and the literature. The original habitat of a strain and the laboratory conditions under which someone measured a trait are distinct attributes. A study relating the two needs observations of both for the same strain.

The [BacDive documentation](https://github.com/LeibnizDSMZ/bacdive-api/tree/22c1f765646933a9cb27b77103bb90373f48bf0e) describes tabular exports of search results and access to multiple records through the version 2 API without registration. The [terms of use](https://bacdive.dsmz.de/about) apply. Permission to redistribute the full collection remains unconfirmed.
## Curated isolate records
The [Bacterial and Viral Bioinformatics Resource Center](https://doi.org/10.1093/nar/gkac1003) (BV-BRC) includes PATRIC. Records from GenBank can recur here with [additional host and phenotype information](https://github.com/BV-BRC/BV-BRC-Docs/blob/master/docroot/quick_references/organisms_taxon/genome_metadata.md). The [bulk service](https://github.com/BV-BRC/BV-BRC-Docs/blob/master/docroot/quick_references/ftp.rst) uses an anonymous guest login. Reuse terms may differ among contributions.

The [BacCurate](https://github.com/ELTEbioinformatics/BacCurate) authors report about 1.5 million BioSample records from selected bacterial taxa in their July 2026 snapshot. They use rules to standardise locations and dates, and a language model to help classify isolation sources. The original text matters where the vocabulary merges habitats. Anonymous bulk access and redistribution terms for the [data](https://baccurate.org/) remain unconfirmed.

Two further sources help interpret published records. [LPSN](https://doi.org/10.1099/ijsem.0.004332) documents synonyms, and [PubMLST](https://doi.org/10.12688/wellcomeopenres.14826.1) describes typing schemes. Both the [LPSN API](https://github.com/LeibnizDSMZ/lpsn-api/tree/c15229e7d1a856bacbe7a8336739f77e79b87078) and the [PubMLST batch service](https://github.com/kjolley/BIGSdb_downloader) require registration, so we exclude them from the catalogue.
## Estimating archive size
The [inventory bundled with the ATB client](https://github.com/AllTheBacteria/atb-cli/blob/cce6a82ac6b1a878cb3efb54aa760c74895cbfca/testdata/atb_agc_files.tsv) lists the sizes of batches in the May 2025 collection. In the Bash example, `base` gives the repository address and `revision` identifies the copy we counted. Specifying the revision keeps the result reproducible if the authors replace the inventory. A newer collection would require its own list.

```bash
# Report a failed transfer even if awk has already read some rows.
set -o pipefail
# The repository address (base) and commit (revision) identify the exact list.
base=https://raw.githubusercontent.com/AllTheBacteria/atb-cli
revision=cce6a82ac6b1a878cb3efb54aa760c74895cbfca
# Allow 45 seconds for the list. Read tab-separated fields with a decimal point.
curl -fsS --max-time 45 "$base/$revision/testdata/atb_agc_files.tsv" |
  LC_ALL=C awk -F '\t' '
    # NR is the input line number. Check the column names and skip the header.
    NR == 1 {
      if ($5 != "md5" || $6 !~ /^size_mb/) exit 1
      next
    }
    {
      rows++                     # One row per file in the inventory.
      size += $6                 # Total size in the units reported by ATB.
      if (length($5)) listed++   # Count files with a recorded checksum.
    }
    END {
      # An empty inventory cannot support a size estimate.
      if (!rows) exit 1
      printf "%d files, %d checksums, %.2f MB\n", rows, listed, size
    }'
```

The inventory lists 1,268 files totalling 102,384.77 MB and includes a checksum for every file. This inventory covers more assemblies than the 89 GB archive for release 0.2.
## Applications to the catalogue and phylogenomics
### Differences between annotations
Among identical assemblies shared by BakRep and ATB we can measure how often the annotations agree on family presence but differ in copy number. The denominator is the number of shared assemblies in which both projects report the family. Keeping the [family definition](families.md) constant would allow us to attribute a discrepancy to annotation of the same material. The number of shared assemblies is at most 661,384, before excluding those with failed annotations.
### Species assignments and tree topology
An ATB tree tip represents a sample. A tip in the GTDB reference tree represents a species cluster. Several ATB samples can correspond to the same cluster, and GTDB may divide a named species among several clusters. These differences affect which relationships we can compare across the two trees.

![GTDB R232 species representatives with unchanged, newly supplied or differing names at each rank relative to NCBI](figures/gtdb-r232-ncbi-species-comparison.svg)

*Comparison of GTDB and NCBI names for species representatives.* GTDB calls the addition of a previously missing name a passive change and a different name an active change. [GTDB R232, original definitions and figure](https://github.com/Ecogenomics/gtdb.ecogenomic.org/blob/a5b8555d9ee18ca1ef621df160a3ff94b210befc/pages/stats/r232.vue), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), unchanged.

In the species column, most differences arise because GTDB supplies a name where NCBI had none. A new label alone leaves the correspondence between gene copies and species intact. Splitting a species into two clusters can change it.

[guenomu](https://github.com/leomrtns/guenomu/blob/033bd1c94db14ef17e547c5f4d2ddc9305e919ac/README.md) can estimate species trees under each assignment and compare support for clades whose membership stays the same. Since guenomu recognises species names within tip labels, a record of the intended assignment of each copy would help us detect accidental matches.

For families with a published gene tree, [genefam-dist](https://github.com/leomrtns/genefam-dist/tree/a49679cbc10c28843ddb285f3e58caa86466072b) can measure the distances to the ATB and GTDB trees for taxa matched across all three trees. If the trees differ only in the placement of taxa missing from that family, the relationships among the remaining taxa may be identical. Reporting the number of taxa represented alongside those distances would help identify such cases.

On a published tree we could display the assembly source alongside the status of the name, as separate annotations of the kind described for [iTOL](https://doi.org/10.1093/nar/gkab301). This would show whether the branches on which many names were previously missing also contain a high proportion of genomes reconstructed from environmental samples.
