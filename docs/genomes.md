# Genome collections
Two projects can describe the same isolate yet disagree about its species or the number of genes in a family. Each observation in the catalogue therefore needs a link to the assembly and its annotation. The overlap between AllTheBacteria and BakRep gives us an opportunity to study such disagreements.

We are considering only data available without a personal account. A free service can still require registration. An open licence permits reuse and redistribution under stated terms, which may include attribution or sharing adaptations under the same licence. The [FAIR principles](https://doi.org/10.1038/sdata.2016.18) concern how easily people and computers can find, access, combine and reuse data. FAIR permits authentication. A persistent identifier helps us cite a record, but by itself says little about access or permission to redistribute it.
## AllTheBacteria
[Hunt et al. (2024, preprint)](https://doi.org/10.1101/2024.03.08.584059) describe [AllTheBacteria](https://allthebacteria.org/) (ATB), a collection of bacterial genomes assembled from public Illumina reads of single isolates. ATB includes samples for which researchers deposited reads without ever submitting an assembly.

The two ATB releases for which we have Bakta archives cover **2,440,377 assemblies**. ATB lists 1,932,812 for release 0.2 and 507,565 additional assemblies for the August 2024 increment. We follow the [status table of 9 April 2026](https://github.com/AllTheBacteria/ATB_website/blob/fbafcd83708512df6c1d778021ec02a3d6c11bf7/src/content/docs/docs/overview.md), which agrees with the Forde group’s total. The accompanying prose gives one more assembly for the increment. The table lists further assemblies for May 2025 without corresponding Bakta annotations.

The [annotation documentation](https://github.com/AllTheBacteria/ATB_website/blob/main/src/content/docs/docs/annotation.md) records a separate status for each attempt to annotate an assembly with Bakta 1.9.4 and its full database 5.1. A failure at this stage leaves the gene content unknown. It would be a mistake to record all families as absent from that sample.
### Storage and access
The [assembly documentation](https://github.com/AllTheBacteria/ATB_website/blob/main/src/content/docs/docs/assemblies.md) gives two sizes for the same release 0.2 genomes. Individually compressed FASTA files occupy about 3.1 TB. In batches of up to approximately 4,000 files compressed together, they occupy 89 GB. The organisers used species assignments from Sylph to help MiniPhy group similar assemblies. Sharing an archive therefore reflects a storage decision. It gives no guarantee about the nearest evolutionary relative of any particular isolate.

The cost of that saving is most apparent on a USB hard drive when the assemblies of interest are scattered among many archives. Reading part of each compressed stream may take much longer than the total volume of the requested records suggests. The annotation archives have a different cost again. ATB reports about 1.3 TB of compressed Bakta JSON for 0.2 and another 0.3 TB for 2024-08, from over 35 TB of raw annotation output. The figure of 89 GB says little about the likely size of a gene catalogue.

ATB describes public bulk archives on the Open Science Framework (OSF). We could not test that service. The [Amazon Web Services registry](https://github.com/awslabs/open-data-registry/blob/main/datasets/allthebacteria.yaml) lists public access without an account to assemblies and metadata, names the MIT licence and describes coverage to August 2024. The [ATB usage statement](https://github.com/AllTheBacteria/ATB_website/blob/main/src/content/docs/docs/faq.md) welcomes use and publication with citation. The registry entry does not establish the terms of separate contributions on OSF.
### Interpreting the metadata
ATB retained the links between samples and runs for its initial batch but lacked the original [European Nucleotide Archive (ENA) snapshot](https://github.com/AllTheBacteria/ATB_website/blob/main/src/content/docs/docs/metadata_sqlite.md). Later exports may omit withdrawn records or contain revised attributes. Even within the August 2024 release, the [flat files and SQLite database](https://github.com/AllTheBacteria/ATB_website/blob/main/src/content/docs/docs/sample_metadata.md) differed in how they treated questionable metadata.

Taxonomic assignments can change without new sequencing. When ATB applied [stricter criteria for accepting species calls](https://github.com/AllTheBacteria/ATB_website/blob/main/src/content/docs/docs/species_id.md) to the combined collection in May 2025, some previously named samples became unclassified. We need to identify the classification used in any comparison of family frequencies across genera.
## Collections derived from ATB
### Forde group metadata
The [December 2026 Forde group release](https://github.com/FordeGenomics/Metadata_AllTheBacteria/tree/0776371a03c1765caaa49e430f58771c755a2732) covers precisely the two assembly batches associated with the Bakta archives. Its two compressed tab-separated tables describe all 2,440,377 genomes and the 2,346,079 that passed the quality criteria, respectively. Each record includes the genome identifier, species, collection year, country, multilocus sequence type and a quality flag.

The authors used the ENA snapshot of 1 August 2024 and recovered information for another 1,563 genomes from an earlier export. Their [curation notes](https://github.com/FordeGenomics/Metadata_AllTheBacteria/blob/0776371a03c1765caaa49e430f58771c755a2732/202408/atb_metadata.ipynb) explain how they treated ambiguous dates and locations. They published the manual corrections alongside the tables. Reducing a date to its year loses the distinction between an observation originally reported to the day and one for which only the year was known. Likewise, a country cannot substitute for a description of the environment in which a sample was collected.

We obtained the complete table without registration. The [overview](databases.md) gives the results. The authors request citation of ATB. We found no separate paper or explicit licence for redistribution of the curated tables at that revision. The table is freely accessible, but we cannot describe it as openly licensed.
### WhatsGNU-ATB
The [WhatsGNU-ATB collection](https://github.com/AllTheBacteria/ATB_website/blob/main/src/content/docs/docs/whatsgnu_panallelome.md) is particularly close to the proposed catalogue. Its authors describe bulk access on OSF without an account to a database of exact protein matches, a list of included genomes and a separate table relating hashes to amino acid sequences.

The authors obtained protein records for **2,438,285 genomes** from the two batches. Their [account of the exclusions](https://github.com/AllTheBacteria/AllTheBacteria/blob/d6fc56cc2c20a7e18268806d1ac5ec58dcafc9d1/reproducibility/All-samples/whatsgnu-panallelome/README.md) explains the difference of 2,092 from the assembly total. For 2,089 genomes the Bakta results were unavailable. Two more had incomplete JSON and one had no entry in the status table. These counts describe the material available to the WhatsGNU team at the time.

[Moustafa and Planet (2020)](https://doi.org/10.1186/s13059-020-01965-w) introduced WhatsGNU to assess protein novelty. In the [ATB implementation](https://github.com/microbialARC/WhatsGNU-ATB) the score for a protein allele is the number of genomes in which that amino acid sequence occurs. A genome counts once even when several loci encode an identical protein. The database also records which genomes contributed to the count. The software carries the GPLv3 licence. The documentation reviewed here gives no separate licence for the complete database.

This distinction matters for paralogues. A second identical copy leaves the score unchanged, while a single amino acid difference gives a different allele even if both proteins belong to the same family. Synonymous nucleotide differences disappear altogether. Consequently, agreement about the set of protein alleles need not imply agreement about copy number, DNA sequence or genomic neighbourhood. The [specialist collections](specialist.md) include a further example of ATB reuse in CABBAGE.
## BakRep and the original 661k
[Fenske et al. (2024)](https://doi.org/10.1099/mgen.0.001305) built [BakRep](https://bakrep.computational.bio/) around the 661,405 assemblies of [Blackwell et al. (2021)](https://doi.org/10.1371/journal.pbio.3001421). Of these, [ATB included 661,384](https://github.com/AllTheBacteria/ATB_website/blob/main/src/content/docs/docs/release_history.md) in release 0.2. Adding the published BakRep cohort to ATB as new isolates would count much of that collection twice.

The [BakRep methods](https://github.com/ag-computational-bio/bakrep-web/blob/90548e53612b8443c4419fdef0643c6859ee725b/src/views/AboutView.vue) identify Bakta 1.7.0 with database 5.0 and GTDB-Tk with reference release R207. Even where the assembly is identical, a difference from ATB can reflect the annotation version or classification. This makes BakRep useful for studying how much the choice of reference affects the description of an isolate.

The maintainers publish a link to a [complete tabular export](https://github.com/ag-computational-bio/bakrep-web/blob/90548e53612b8443c4419fdef0643c6859ee725b/src/views/DownloadView.vue) and describe [batch access](https://github.com/ag-computational-bio/bakrep-cli) to annotations and quality reports. Neither description mentions a personal account. We have not tested anonymous access. The GPLv3 licence for the software does not establish redistribution terms for the records.
## Samples, runs and assemblies
[Leinonen et al. (2011)](https://pmc.ncbi.nlm.nih.gov/articles/PMC3013647/) describe how the international nucleotide archives share sequencing data. The European Nucleotide Archive (ENA), the Sequence Read Archive (SRA) at NCBI and the DNA Data Bank of Japan (DDBJ) exchange public records. The same accession appearing in two archives usually reflects that exchange. Counting the copies independently would overstate the number of observations.

[Barrett et al. (2012)](https://doi.org/10.1093/nar/gkr1163) describe the roles of BioProject and BioSample. A project groups related submissions. A BioSample record describes material submitted for study and can be associated with several experiments. Each experiment may have several runs. ATB can associate more than one run with a single assembly. This helps explain why a collection of runs, even one restricted to a particular study, can have many more rows than a table of assemblies.

For geography and dates we are usually interested in the collection of the specimen. The address of the submitting institution, the date of sequencing and the date on which a record became public can all be well documented when the collection details are missing. None can safely replace the missing value. The [SRA registry](https://github.com/awslabs/open-data-registry/blob/9e80aa3440d30163bb45dbfe3c39042e8eb22fdc/datasets/ncbi-sra.yaml) lists bulk metadata separately from the sequence files and describes daily updates under NCBI and NIH policies. A contemporary copy may give a different answer from the [ENA snapshots used in ATB](download.md). The retrieval date belongs with each source.
## GenBank and RefSeq
[GenBank](https://www.ncbi.nlm.nih.gov/genbank/) preserves submissions, whereas [RefSeq](https://doi.org/10.1093/nar/gkv1189) provides reference records maintained by the US National Center for Biotechnology Information (NCBI). A GenBank assembly accession beginning with `GCA_` and a paired RefSeq accession beginning with `GCF_` can refer to the same underlying isolate. The version suffix matters when the assembly changes. A further assembly made by ATB from the original reads may differ from both.

The [NCBI Datasets documentation](https://github.com/ncbi/datasets) and [O’Leary et al. (2024)](https://doi.org/10.1038/s41597-024-03571-y) describe bulk packages with annotations where available and metadata reports in JSON Lines format. Public assembly records are accessible without an account and cover technologies and projects outside the ATB sampling frame. The [NCBI data policy](https://www.ncbi.nlm.nih.gov/home/about/policies/) distinguishes the availability of submitted records from rights that other parties may hold.
## Genome Taxonomy Database
[Parks et al.](https://doi.org/10.1093/nar/gkab776) describe how the Genome Taxonomy Database (GTDB) relates species clusters to a genome phylogeny. [Release R232, dated 15 April 2026](https://github.com/Ecogenomics/gtdb.ecogenomic.org/blob/a5b8555d9ee18ca1ef621df160a3ff94b210befc/pages/stats/r232.vue), included 878,998 bacterial genomes assigned to 189,801 species clusters. Another 22,343 genomes were archaeal. The bacterial total includes genomes assembled from metagenomes and genomes from single cells as well as isolates.

Representatives are useful when we want to describe the taxonomic breadth of a family. Restricting the catalogue to those representatives would discard variation within each species cluster and change the meaning of a frequency estimate. For a survey across genera, the full classification and the assembly to which each assignment applies are more informative than the representative tree alone.

GTDB publishes [bulk releases](https://gtdb.ecogenomic.org/downloads) of the taxonomy, trees and genome metadata. Its [list of public mirrors](https://github.com/Ecogenomics/gtdb.ecogenomic.org/blob/a5b8555d9ee18ca1ef621df160a3ff94b210befc/pages/downloads.vue) gives direct links without a registration step. Its [licensing statement](https://github.com/Ecogenomics/gtdb.ecogenomic.org/blob/a5b8555d9ee18ca1ef621df160a3ff94b210befc/pages/licenses.vue) specifies CC BY-SA 4.0 for the database and GPLv3 for GTDB-Tk. Attribution and share-alike obligations matter if we distribute an adapted taxonomy.
### Taxa represented only by environmental genomes
![Proportion of taxa at each rank in GTDB R232 represented only by isolates, only by environmental genomes, or by both](https://raw.githubusercontent.com/Ecogenomics/gtdb.ecogenomic.org/a5b8555d9ee18ca1ef621df160a3ff94b210befc/assets/images/stats/r232/genome-category-per-rank-cvd.svg)

*Sources of genomes in GTDB R232.* The GTDB team counts taxa at each rank, including both bacteria and archaea. Environmental genomes here comprise MAGs and single-amplified genomes. A phylum can contain both sources even when no individual species in it has been sampled by both routes. [Original figure and definitions](https://github.com/Ecogenomics/gtdb.ecogenomic.org/blob/a5b8555d9ee18ca1ef621df160a3ff94b210befc/pages/stats/r232.vue), GTDB, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), unchanged.

In the right-hand panel roughly half the genomes are isolates. In the left-hand panel about four fifths of species clusters contain only environmental genomes. These observations are compatible because the number of genomes per species varies so much. An isolate collection can cover a large fraction of the genomes deposited in public databases while missing most of the species represented in GTDB.
## Strains and their names
A microbiologist may deposit the same strain in two culture collections. Each collection assigns a number, and researchers who later sequence material from either deposit may register their own samples. Counting collection numbers, strains or sequencing projects gives three legitimate answers to different questions. For a study of the geographical distribution of a family, the relevant event might be the original isolation, which happened only once.
### StrainInfo
[Lissin et al. (2025)](https://doi.org/10.1093/database/baaf059) describe how StrainInfo relates the designations of a microbial strain to its deposits in different collections. A strain has a persistent StrainInfo identifier and a DOI. The German Collection of Microorganisms and Cell Cultures (DSMZ) retains [earlier versions of each record](https://github.com/LeibnizDSMZ/StrainInfo/blob/124a7189defff86671d3bdc2e3ebe52f0ee501e5/strinf/frontend/src/md/about/info.mdx) as curators add information.

The [Human Intestinal Bacteria Collection](gut.md) illustrates the value of these links. The strain DOI connects deposits that would be difficult to recognise from the assembly accessions alone. Conversely, the fact that two assemblies refer to the same strain does not guarantee that they agree across the gene families of interest. The history of the deposits and the identity of the sequences answer different questions.

DSMZ publishes StrainInfo strain data under [CC BY 4.0](https://github.com/LeibnizDSMZ/StrainInfo/blob/124a7189defff86671d3bdc2e3ebe52f0ee501e5/strinf/frontend/src/ts/constants/page/copy.ts). The site offers archives for individual strains. We could not establish whether a complete versioned export is available. The [list of contributing services](https://github.com/LeibnizDSMZ/StrainInfo/blob/124a7189defff86671d3bdc2e3ebe52f0ee501e5/strinf/frontend/src/md/about/services.mdx) includes BacDive and LPSN. Agreement among the three about a collection number may therefore have a single source.
### BacDive
In the Bacterial Diversity Metadatabase (BacDive), curators bring together descriptions of bacterial and archaeal strains from culture collections and the literature. [Reimer et al. (2022)](https://doi.org/10.1093/nar/gkab961) describe the range of phenotypic and environmental information attached to a strain. Where genome accessions are available, this material can complement the original description in BioSample.

For ecological comparisons the distinction between the source of a strain and the conditions under which it was characterised matters. A reported laboratory observation can tell us something about the phenotype of a deposited strain even when little is known about its original habitat. Conversely, an isolation source may be recorded in the absence of any measurement of the trait of interest. The number of strains with both observations can be considerably smaller than the number with either one.

The [BacDive documentation](https://github.com/LeibnizDSMZ/bacdive-api/tree/22c1f765646933a9cb27b77103bb90373f48bf0e) describes tabular exports of search results and access to multiple records through an API. Version 2 requires no registration. The [BacDive terms of use](https://bacdive.dsmz.de/about) still apply. We could not establish permission to redistribute the full collection.
## Curated isolate records
The [Bacterial and Viral Bioinformatics Resource Center](https://doi.org/10.1093/nar/gkac1003) (BV-BRC) now includes PATRIC. Public holdings include reannotated genomes with [metadata](https://github.com/BV-BRC/BV-BRC-Docs/blob/master/docroot/quick_references/organisms_taxon/genome_metadata.md) about hosts and phenotypes. Records drawn from GenBank can recur here with more attributes. The documented [bulk service](https://github.com/BV-BRC/BV-BRC-Docs/blob/master/docroot/quick_references/ftp.rst) uses an anonymous guest login. We found no common licence for every contribution.

[BacCurate](https://github.com/ELTEbioinformatics/BacCurate) addresses a narrower question. Its developers report coverage of about 1.5 million BioSample records from selected bacterial taxa in the 9 July 2026 snapshot. They standardise geographical information and dates by rules, but use a language model to help assign descriptions of the isolation source to a controlled vocabulary. Those assignments are interpretations of submitted text. For ecological work the original description remains important, particularly where the vocabulary merges distinct habitats. The authors point to a [separate data site](https://baccurate.org/). The software repository does not establish whether anonymous bulk access or redistribution is possible.
### Services requiring registration
The List of Prokaryotic names with Standing in Nomenclature ([LPSN](https://doi.org/10.1099/ijsem.0.004332)) documents synonyms, useful when a transfer between genera has changed the name of a species. Its [API](https://github.com/LeibnizDSMZ/lpsn-api/tree/c15229e7d1a856bacbe7a8336739f77e79b87078) requires free registration.

[PubMLST](https://doi.org/10.12688/wellcomeopenres.14826.1) provides typing profiles whose numbers have meaning only within the corresponding scheme. We exclude its [authenticated batch service](https://github.com/kjolley/BIGSdb_downloader) and the LPSN API as sources for this catalogue.
## Estimating archive size
The [archive inventory bundled with the ATB client](https://github.com/AllTheBacteria/atb-cli/blob/cce6a82ac6b1a878cb3efb54aa760c74895cbfca/testdata/atb_agc_files.tsv) gives the sizes of batches in the May 2025 collection. The Bash example reads only the inventory. The variable `base` gives the address of the repository. The variable `revision` identifies the copy that contains the file list used here. The last part of the address selects the table within that copy. The total describes those files alone. To estimate the size of a different collection we would need its inventory.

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

We counted 1,268 files totalling 102,384.77 MB. Each entry included a checksum. We did not verify the archive contents. The 89 GB figure above concerns a smaller collection, release 0.2. The two figures therefore cannot tell us how much space a different compression method would save.
## Applications to the catalogue and phylogenomics
### Differences between annotations
The Blackwell isolates shared by BakRep and ATB allow us to measure the effect of annotation on copy number. Among identical assemblies, the proportion for which the annotations agree on presence but disagree on copy number measures one source of uncertainty in our catalogue. A difference between annotations of the same assembly cannot be attributed to divergence between isolates. Where the assemblies themselves differ, that interpretation no longer holds.

An immediate distinction concerns the denominator. Only assemblies with interpretable annotations in both collections can contribute to this comparison. The 661,384 Blackwell assemblies in ATB give an upper bound. Restricting the comparison to WhatsGNU scores would hide repeated identical copies. The [discussion of pangenomes](families.md) explains why a change in the definition of a family can also change the counts.
### Species assignments and tree topology
A strain may have different collection numbers, several assemblies and more than one published species name. We would keep those relationships separately in the catalogue. A named species and a GTDB cluster may include different sets of strains. The choice can affect the number of taxa represented on a tree even when the set of sequences stays fixed.

![GTDB R232 species representatives with unchanged, newly supplied or differing names at each rank relative to NCBI](https://raw.githubusercontent.com/Ecogenomics/gtdb.ecogenomic.org/a5b8555d9ee18ca1ef621df160a3ff94b210befc/assets/images/stats/r232/ncbi-compare-species-cvd.svg)

*Comparison of GTDB and NCBI names for species representatives.* GTDB calls the addition of a previously missing name a passive change and a different name an active change. A change of nomenclature need not alter a single branch. [GTDB R232, original definitions and figure](https://github.com/Ecogenomics/gtdb.ecogenomic.org/blob/a5b8555d9ee18ca1ef621df160a3ff94b210befc/pages/stats/r232.vue), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), unchanged.

In the species column, most differences arise because GTDB supplies a name where NCBI had none. Treating every difference as a conflict between two assignments would therefore exaggerate the disagreement.

[guenomu](https://github.com/leomrtns/guenomu/blob/033bd1c94db14ef17e547c5f4d2ddc9305e919ac/README.md) can estimate the sensitivity of inferred species relationships to the assignment of isolates to species by comparing the support for shared clades under the two classifications. A pure change of name should leave the correspondence between gene copies and species intact. A split of a species into two clusters can change that correspondence. The software recognises species names within tip labels, so an unintended match could also move a copy from one taxon to another. Recording the intended assignments would help distinguish these explanations.

[genefam-dist](https://github.com/leomrtns/genefam-dist/tree/a49679cbc10c28843ddb285f3e58caa86466072b) can identify families that distinguish two published reference trees for the same taxa by comparing the distances from each family tree to both references. If the trees differ only in the placement of taxa missing from a family, the remaining relationships may be identical. Reporting the number of represented taxa alongside the distances would help distinguish such families from those that span the disputed branches. The GTDB and NCBI names in the figure alone cannot supply the two reference topologies.

On a published tree we could display the assembly source alongside the status of the name, as separate annotations of the kind described for [iTOL](https://doi.org/10.1093/nar/gkab301). This would show whether the branches on which many names were previously missing also contain a high proportion of genomes reconstructed from environmental samples.
