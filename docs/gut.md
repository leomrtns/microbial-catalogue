# Human gut collections
For the human gut, we can compare what survives several rounds of genome selection. HRGM2 is particularly useful because its authors released the genomes they excluded during dereplication as well as those they retained. HiBC answers a different question. For a cultured isolate, it may be possible to establish whether two collections hold the same strain under different names.

The distinction matters for counts of gene families. A species can have hundreds of sequenced genomes and a family found in only a few of them. If the species representative lacks that family, a catalogue of representatives misses the association. Conversely, assigning the entire species pangenome to the representative would put families together that may never have occurred in the same genome.
## UHGG and UHGP
[Almeida et al. (2021)](https://doi.org/10.1038/s41587-020-0603-3) combined genomes from isolates with metagenome-assembled genomes (MAGs) in the Unified Human Gastrointestinal Genome collection (UHGG). They reported 204,938 non-redundant genomes in 4,644 species clusters. The companion Unified Human Gastrointestinal Protein catalogue (UHGP) contained more than 170 million protein sequences. The two catalogues describe the same underlying material at different levels.

For a question about the distribution of a family across genera, the important link is between each predicted protein and its source genome. A cluster representative can stand for many proteins from many genomes. Even a list of all the genera associated with a cluster leaves open how many copies occurred together in each genome. A UHGP cluster defined at 50% amino acid identity need not correspond to a UniRef50 cluster. The starting collections differ and the same nominal threshold does not specify how sequences were grouped.

MGnify now distributes [UHGG v2.0.2](https://www.ebi.ac.uk/metagenomics/genome-catalogues/human-gut-v2-0-2). A [May 2026 inventory of MGnify records](https://github.com/inspirewind/awesome-mag/blob/de1ab0cbaa0ad7e9a260be6aeacb70cf5479dac5/sources/mgnify/notes.md) lists 289,232 genomes before clustering and 4,744 species representatives for this release. Subtracting the 204,938 genomes in the original paper from 289,232 would give a misleading estimate of the number added. The two counts refer to different stages of selection.

The public [release directory](https://ftp.ebi.ac.uk/pub/databases/metagenomics/mgnify_genomes/human-gut/v2.0.2/) includes the metadata table `genomes-all_metadata.tsv` and a versioned guide to the bulk files. [Gurbich et al. (2023)](https://doi.org/10.1016/j.jmb.2023.168016) describe how MGnify organises its catalogues. Counting UHGG and the human gut collection in MGnify as two cohorts would duplicate the same resource.
## HRGM
In the first Human Reference Gut Microbiome catalogue, [Kim et al. (2021)](https://doi.org/10.1186/s13073-021-00950-7) supplemented UHGG with 29,082 genomes reconstructed from samples collected in Korea, India and Japan. This extended coverage of populations under-represented in the earlier collection. A difference in gene frequency between the two catalogues could therefore arise from a change in the geographical distribution of the samples. Much of the underlying material was shared.

For [HRGM2](https://www.decodebiome.org/HRGM/), [Ma et al. (2026)](https://doi.org/10.1038/s41564-025-02206-1) restricted the collection to near-complete genomes from 41 countries. They distinguished species clusters at 95% average nucleotide identity from a further grouping of similar genomes within species. Neither criterion establishes identity across our chosen families, including the sequences of paralogues.

The authors list several products from the same material in their [inventory of public deposits](https://github.com/netbiolab/HRGM2/blob/8a2c87da2be56305f60a07fa480249e01bde06ee/DATA.md). Archive sizes are approximate figures from an [independent inventory](https://github.com/inspirewind/awesome-mag/blob/de1ab0cbaa0ad7e9a260be6aeacb70cf5479dac5/sources/hrgm/download.md). Additional space would be needed for unpacking and for any annotations stored separately.

| HRGM2 product | Contents | Compressed archive |
| --- | --- | ---: |
| Input genomes | 230,632 genomes before dereplication | 179 GB |
| Non-redundant genomes | 155,211 genomes retained within species | 114 GB |
| Species representatives | One genome for each of 4,824 species | 3.5 GB |
| Pangenomes | Gene complements summarised by species | 395 GB |

The [metadata deposit](https://doi.org/10.5281/zenodo.19480672) covers all 230,632 input genomes, with separate tables for species clusters and taxonomic assignments under GTDB release 220. This is a practical starting point for a small review of real records. We can ask how many original sources are identifiable among the 75,421 records omitted from the non-redundant set. That difference alone tells us nothing about how many distinct sequences of the families of interest were lost.

For 2,639 species there are multiple retained genomes and the authors supply tables of gene presence and absence. For the other 2,185 species the pangenome consists of the sole retained genome. Any comparison of variation within species must distinguish these cases. The separate protein catalogue includes tables linking representatives to cluster members at several identity thresholds. The authors also describe a filter against frequent paralogues in the [selection of taxonomic markers](https://github.com/netbiolab/HRGM2/blob/8a2c87da2be56305f60a07fa480249e01bde06ee/README.md). The markers would omit precisely some of the families of interest here.

The HRGM2 repository carries a CC BY 4.0 notice. The independent inventory reports CC0 for the Zenodo data records. The licence attached to each deposit is the relevant one for redistribution.
## HumGut
[Hiseni et al. (2021)](https://pubmed.ncbi.nlm.nih.gov/34330336/) ranked genomes by how commonly they occurred in metagenomes from healthy people. The [HumGut2 release notes](https://github.com/larssnip/HumGut/blob/843961a1983e171ab7e71c3a6be2416f6db00aee/README.md) describe 31,225 representatives selected at 97.5% whole-genome identity. They list a public archive of about 18 GB and a separate metadata table covering both the 97.5% clusters and coarser groups at 95%.

HumGut2 draws on RefSeq and UHGG. Its `source` field records the collection of origin. The authors distinguish `prevalence_score`, an average sequence identity over 3,534 metagenomes, from `metagenomes_present`, the number meeting their criterion for detection. Neither value measures the prevalence of each gene in a representative. The integer identifiers supplied for GTDB taxa are local to HumGut. Matching those integers to NCBI taxon numbers would introduce false links.
## HiBC
The Human Intestinal Bacteria Collection ([Hitch et al., 2025](https://doi.org/10.1038/s41467-025-59229-9)) comprises cultured isolates. The [HiBC portal](https://hibc.rwth-aachen.de/) associates a strain identifier with an assembly accession and quality estimates. A StrainInfo DOI links designations used by different culture collections. Several assemblies of one strain can differ in completeness, and several deposited strains can come from one donor. An assembly count therefore answers neither how many strains are represented nor how many people were sampled.

The [portal documentation and interface](https://github.com/ClavelLab/hibc/blob/131ad93ed0e6ddec076bf2635dd4bd31000911da/app/app.R) point to separate public Zenodo deposits for [isolate and genome metadata](https://doi.org/10.5281/zenodo.15282166) and [genome assemblies](https://doi.org/10.5281/zenodo.12755497). These bulk records have their own versions. The metadata include assembly checksums, useful for recognising the same file under two names. A difference between file checksums need not imply any difference in gene content.
## proGenomes and habitat labels
[proGenomes](https://progenomes.embl.de/) covers bacteria and archaea across habitats. [Fullam et al. (proGenomes4)](https://doi.org/10.1093/nar/gkaf1208) describe approximately two million consistently annotated genomes. The [public download catalogue in the project client](https://github.com/BigDataBiology/progenomes-cli/blob/ab59d699d9286e6c55455833e0b8c23e03d839c2/progenomes/download.py) includes representatives and their functional annotations, cluster membership and a list of excluded genomes. The number in the paper should not be used as the number of representatives.

For [proGenomes3](https://academic.oup.com/nar/article/51/D1/D760/6835361), a [published list of subsets](https://github.com/deepomicslab/LocalHGT/blob/b7b1a69a8cd027ee6aa410091464b5c849934e6e/README.md) includes host-associated representatives. That category extends beyond the human intestine. We could not establish a separate release, publication or bulk archive under the name **proGenomes.Gut**. A subset identified only by this label would need a release number and an account of how the authors assigned habitat.

For HumGut2, HiBC and proGenomes, we found public distribution routes but did not establish a common licence for redistributing the underlying records. The same qualification applies to data contributed to MGnify by different studies.
## Other hosts and body sites
The label ‘gut’ can obscure as much variation as the label ‘host-associated’. A comparison of samples from the human mouth with human faecal samples concerns two habitats in the same host species. A comparison of human faeces with the contents of the bovine rumen changes both the host and the part of the digestive tract sampled. The collections below differ in how far we can separate those effects.
### Human oral microbiome
[Cha et al. (2025)](https://doi.org/10.1016/j.chom.2025.10.013) describe the Human Reference Oral Microbiome ([HROM](https://www.decodebiome.org/HROM/)). The authors retained 72,641 high-quality genomes representing 3,426 species. For comparisons with UHGG it matters where in the mouth the material was collected. Saliva and dental plaque, for instance, are distinct sample types even when the donor is the same. Where a study reports only ‘oral’, we should preserve that level of resolution.

The [May 2026 inventory](https://github.com/inspirewind/awesome-mag/blob/de1ab0cbaa0ad7e9a260be6aeacb70cf5479dac5/sources/hrom/download.md) lists a public archive of non-redundant genomes of approximately 76 GB. The tables describing species and the genomes assigned to each species occupy about 1.8 MB and 23 MB respectively. The companion protein collection, HROP, illustrates a further consideration for storage. At 50% identity the representatives occupy about 522 MB, whereas the table describing the clusters occupies 5.8 GB. For our purposes, an estimate based on the representative proteins alone would omit much of the information needed to trace a family back to its members.
### Cattle rumen
For the second release of Rumen Uncultured Genomes (RUG2), [Stewart et al. (2019)](https://doi.org/10.1038/s41587-019-0202-3) reported 4,941 MAGs from 283 cattle. They reused material from an [earlier study of 913 genomes](https://doi.org/10.1038/s41467-018-03317-6). The two publications therefore overlap even where the authors reconstructed different genomes from the same sample.

The [authors' inventory](https://github.com/vetgenomics/vetgenomics.github.io/blob/c41fc36f1cdd111da1bf896c070c5aeb34003240/metagenomics/stewart2019/index.md) describes 288 assemblies under the heading of primary metagenome assemblies and lists 20,567 candidate bins from which the authors selected the final collection. The European Nucleotide Archive holds assemblies, including candidates outside that selection. The [Edinburgh DataShare deposit](https://doi.org/10.7488/ds/2470) groups protein predictions and annotations with the accompanying tables in a single public archive. The [record of the deposited files](https://github.com/inspirewind/awesome-mag/blob/de1ab0cbaa0ad7e9a260be6aeacb70cf5479dac5/sources/rug2/notes.md) distinguishes the candidate bins from the published selection.

The [detailed manifest](https://github.com/vetgenomics/vetgenomics.github.io/blob/c41fc36f1cdd111da1bf896c070c5aeb34003240/metagenomics/stewart2019/metagenome_assemblies.md) distinguishes assemblies of single samples from co-assemblies of several samples. We can check the distinction directly from the accompanying CSV in Python. The script reads the metadata column `assembly_type` and counts each entry once.

```python
import csv, io
from collections import Counter
from urllib.request import urlopen

base = "https://raw.githubusercontent.com/vetgenomics/vetgenomics.github.io"
revision = "c41fc36f1cdd111da1bf896c070c5aeb34003240"
path = "metagenomics/stewart2019/metagenome_assemblies.csv"
with urlopen(f"{base}/{revision}/{path}", timeout=30) as response:
    rows = csv.DictReader(io.TextIOWrapper(response, encoding="utf-8", newline=""))
    counts = Counter(row["assembly_type"].strip() for row in rows)
for category, count in counts.most_common():
    print(category, count)
print("Assemblies", sum(counts.values()))
```

The 282 single-sample assemblies and six co-assemblies account for all 288 entries. We cannot recover the number of cattle by adding these figures. A co-assembly can also share material with the individual assemblies, so subtracting six would not establish the number of animals either.
### Ruminant digestive tract
In the [RGMGC collection](https://rummeta.njau.edu.cn/), [Xie et al. (2021)](https://doi.org/10.1186/s40168-021-01078-x) sampled ten regions of the digestive tract across seven ruminant species. Their 370 samples yielded an integrated catalogue of approximately 154 million non-redundant genes and a separate collection of 10,373 non-redundant MAGs. The authors subsequently published a [correction](https://doi.org/10.1186/s40168-022-01426-5). The supplementary sample table is important here. Samples from several parts of one animal provide information on differences between sites within that animal. Counting each as a separate animal would overstate the number of independent hosts.

The project distributes nucleotide and protein catalogues in bulk. The [archive inventory](https://github.com/inspirewind/awesome-mag/blob/de1ab0cbaa0ad7e9a260be6aeacb70cf5479dac5/sources/rgmgc/notes.md) also identifies separate public deposits for the genome assemblies and [predicted proteins](https://doi.org/10.6084/m9.figshare.14176574). A gene can occur in the integrated catalogue without a reliable assignment to any one MAG. We can retain the association with the sampled site even when the genus remains uncertain.

For these three collections the cited inventories establish routes to public files. We could not confirm a licence covering redistribution of all the files from any of the three collections.
## Gene associations with habitat
[Phylogenize2](https://github.com/pbradleylab/phylogenize/blob/cfb73417131e7f06f8cb3b243ee4c838f93a5018/README.md) is a useful comparison for this part of the project. Building on [Bradley et al. (2018)](https://doi.org/10.1371/journal.pcbi.1006242), the authors relate patterns of species occurrence to gene content while accounting for shared ancestry. They report matching proteins to UniRef50 and UHGP, among other sources. Their [human gut reference](https://zenodo.org/records/18706603) covers 3,445 species drawn from MGnify v2.0.2. The publication describes the earlier method. The linked repository documents the later database.

Such an association can arise when a lineage is common in a habitat and a family is common in that lineage. It remains possible that the particular strains sampled there lack the family. We should preserve the distinction between a gene observed in the assembly from a sample and one attributed to that sample from the pangenome of a species found there.

<figure class="comparison">
<figcaption>Genomes represented at three stages of HRGM2</figcaption>
<div style="--share: 100.000%"><span>Before dereplication</span> <strong>230,632</strong></div>
<div style="--share: 67.298%"><span>After dereplication</span> <strong>155,211</strong></div>
<div style="--share: 2.092%"><span>One per species</span> <strong>4,824</strong></div>
</figure>

Each bar represents a different selection from the same original collection. The last includes about 2.1% of the genomes but retains one member of every species cluster. The proportion of gene families retained cannot be inferred from that percentage. Original plot based on the [HRGM2 authors’ inventory](https://github.com/netbiolab/HRGM2/blob/8a2c87da2be56305f60a07fa480249e01bde06ee/DATA.md), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
## What remains after choosing representatives?
HRGM2 offers an unusual opportunity to examine a decision often made before publication. We can distinguish the species for which only one genome was available after dereplication from those for which the authors selected one representative among several candidates. The distinction matters when describing how variable a family is within a species. With one genome we have no observation of that variation.

The catalogue could retain both the membership of each published group and the reason why a genome occurs in a particular subset. For a comparison of human and ruminant gut collections, the host and the anatomical site would remain attributes of the specimen. Neither identifies the bacterial species represented by a tip. The distinction becomes particularly important where several anatomical sites were sampled from one animal.

For **guenomu**, consider the question of whether the relationships inferred among bacterial species depend on which study contributed their representatives. If the choice of representative changes the set of families observed, part of the difference between the resulting species-tree distributions may arise because different families contributed to each. In a family with several sequences from the same species, copies at different loci in one isolate have a different interpretation from the same locus sampled across strains.

For **genefam-dist** the corresponding question concerns the stability of the signal of a family. When comparing two published trees for that family, we would want to know which changes in the vector of distances coincide with the loss of a taxon and which concern relationships among taxa present in both studies. The HRGM2 membership records give a biological interpretation to one possible source of that loss.

The [Phylogenize2 study resources](https://github.com/pbradleylab/phylogenize/blob/cfb73417131e7f06f8cb3b243ee4c838f93a5018/README.md) address a further question about the association between gene content and habitat after accounting for shared ancestry. A strong association with the gut can coexist with a family tree that agrees closely with the species tree. One observation concerns where the organisms occur. The other concerns how the copies are related.
