# Logan and Logan50
Logan is the strongest alternative considered here for extending the catalogue beyond bacterial isolates. It also illustrates why the unit of observation matters. In AllTheBacteria (ATB) we start with a bacterial assembly. In Logan we start with a sequencing run. A single environmental run can contain DNA from hundreds of organisms, while a laboratory may have sequenced one isolate in several runs.
## Scope
[Chikhi et al.](https://doi.org/10.1101/2024.07.30.605881) describe the original project in *Logan: Planetary-Scale Genome Assembly Surveys Life’s Diversity*. The [authors’ documentation](https://github.com/IndexThePlanet/Logan/tree/e88be6b018c14222ee7a57451fd3be92fcae0672) and the [AWS registry entry](https://github.com/awslabs/open-data-registry/blob/9e80aa3440d30163bb45dbfe3c39042e8eb22fdc/datasets/pasteur-logan.yaml) cite the bioRxiv preprint. The coverage differs between the nucleotide and protein collections.

The team assembled public records from the Sequence Read Archive (SRA), including DNA and RNA experiments across the domains of life. Logan and ATB draw on some of the same submissions to the international nucleotide archives. The Logan authors describe assembling the reads themselves. We therefore regard Logan as an independent reanalysis of partly overlapping material. An assembly obtained twice from the same reads contributes no new sampling event.

Logan distributes two representations of each run where available. A [unitig](https://github.com/IndexThePlanet/Logan/blob/e88be6b018c14222ee7a57451fd3be92fcae0672/Unitigs.md) follows an unbranched path in a graph of overlapping sequence fragments. At a branch, alternative paths can reflect variation among organisms, sequencing errors or repeats. The shorter paths retain more of these alternatives. In making longer [contigs](https://github.com/IndexThePlanet/Logan/blob/e88be6b018c14222ee7a57451fd3be92fcae0672/Contigs.md), the authors resolve or remove some of them. This choice matters if a small difference between two copies is precisely what interests us.

The distinction also affects the meaning of abundance. The authors report approximate mean counts of short sequence fragments along a unitig. Repeated sequencing of the same material increases those counts. Neither the number of unitigs nor their reported abundance tells us how many copies of a gene occurred in one genome.
## Coverage and storage
The [Logan inventory](https://github.com/IndexThePlanet/Logan/blob/e88be6b018c14222ee7a57451fd3be92fcae0672/Stats-v1.2.md) covers public runs through December 2025. Compressed unitigs from 38.1 million runs occupy 4.58 PB. Compressed contigs from 37,377,661 runs occupy 684 TB. The authors report coverage of 99.5% for unitigs and 92.3% for contigs by volume of SRA sequence. Neither percentage measures the proportion of bacterial species represented or the probability of recovering a particular family.

Even the [subset of metagenomes available by December 2023](https://github.com/IndexThePlanet/Logan/blob/e88be6b018c14222ee7a57451fd3be92fcae0672/Stats-v1.md) occupied 43.4 TB of compressed contigs. The authors counted 4.79 million metagenomes by one definition and 5.87 million by another that used the submitted organism description. A comparison of environments therefore depends on how the investigators classified the libraries.
## Logan proteins
The [protein release](https://github.com/IndexThePlanet/Logan/blob/e88be6b018c14222ee7a57451fd3be92fcae0672/Proteins.md) is of more immediate interest for this project. The documented proteins come from **contigs through December 2023**. The authors subsequently [reported spurious repetitions and errors in the treatment of short branches](https://github.com/IndexThePlanet/Logan/blob/e88be6b018c14222ee7a57451fd3be92fcae0672/Stats-v1.1.md) in those contigs. Apparent duplications in this set therefore need particular caution. They clustered proteins classed as complete by Prodigal at 50% identity with MMseqs2. Their documentation distinguishes human-associated from non-human-associated accessions. Those labels describe the source material. They do not identify the organism that encoded each protein.

The table gives the compressed sizes quoted by the authors. The last two rows describe the same associations ordered in opposite directions.
| Product | Human-associated | Non-human-associated |
| --- | ---: | ---: |
| All predicted proteins | 283 GiB | 1.8 TiB |
| Logan50 representatives | 5.5 GiB | 253 GiB |
| Protein to cluster | 347 GiB | 1.1 TiB |
| Cluster to protein | 235 GiB | 806 GiB |

There are two quite different reasons to keep a membership table. Starting with a protein, we may want to know the cluster to which the authors assigned it. Starting with a cluster, we may want to count its distinct source records. The authors supply indexed, compressed tables for both questions. They also group the protein sequences by cluster. This is a useful precedent for keeping the catalogue separate from the sequences, particularly on a disk where opening many small files is expensive.

Together the two sets of representatives occupy 258.5 GiB. Adding the two cluster-to-protein tables brings the total to about 1.27 TiB, or 1.40 TB in decimal units. Adding all predicted proteins to that selection brings it to about 3.35 TiB, or 3.68 TB. These estimates use the published rounded figures and exclude indices, temporary files and the existing ATB collection. No transfer speed or working space has been measured. The smaller selection fits the proposed budget of a few terabytes. It lacks the sequences of most individual members.

A Logan50 representative cannot stand for the sequence of every member in a study of exact identity. A protein fragmented at a contig boundary may also be missing from the set classed as complete. Finally, [UniRef50](families.md) and Logan50 have different source populations and rules for admitting proteins. The shared number in their names gives us no correspondence between their identifiers. The protein documentation does not establish that the clusters include the corrected contigs or the later runs.

<figure class="comparison">
<figcaption>Compressed space occupied by two selections from Logan50</figcaption>
<div style="--share: 19.892%"><span>Representatives only</span> <strong>258.5 GiB</strong></div>
<div style="--share: 100.000%"><span>With cluster membership</span> <strong>1,299.5 GiB</strong></div>
</figure>

Both selections cover the human-associated and non-human-associated sets. The second includes the cluster-to-protein tables. The bars use a common scale starting at zero. Figures calculated from the [Logan protein release notes](https://github.com/IndexThePlanet/Logan/blob/e88be6b018c14222ee7a57451fd3be92fcae0672/Proteins.md).
## Metadata and search
The [accession inventory](https://github.com/IndexThePlanet/Logan/blob/e88be6b018c14222ee7a57451fd3be92fcae0672/SRA_list.md) is a much smaller resource. The authors report an 11 GB compressed CSV for v1.2 containing the SRA metadata available to them for runs with unitigs. They also describe a smaller selection of taxonomic and library fields. An organism name supplied for a mixed sample may describe the habitat or community as a whole.

The separate v1.2 Parquet table contains assembly statistics such as total sequence length and number of contigs. The authors warn that some accessions present in Logan are absent from the statistics. There are thus at least three populations to distinguish when reporting coverage, namely runs in the inventory, runs with contigs and runs with statistics. None of these lists establishes the completeness of sample geography or collection dates.

[Logan Search](https://github.com/IndexThePlanet/LoganSearch) is a public search service based on an index of unitigs. A match indicates that a run may contain the query. It does not establish which member of a community contributed the sequence. Even two genuine matches in one run may come from different organisms. The service description does not establish that its index and the downloadable v1.2 inventory have identical coverage.
## Access and interpretation
Institut Pasteur lists the compressed files in a public S3 bucket. The [authors describe access without an AWS account](https://github.com/IndexThePlanet/Logan/blob/e88be6b018c14222ee7a57451fd3be92fcae0672/SRA_list.md). The AWS Registry of Open Data gives no single open licence for all of the material. The registry refers users to [NCBI policy](https://www.ncbi.nlm.nih.gov/home/about/policies/) and the [NIH Genomic Data Sharing Policy](https://osp.od.nih.gov/scientific-sharing/genomic-data-sharing/). Public access alone does not establish unrestricted rights to redistribute all linked sample information. We checked the release documentation and registry entry. We did not test the file service or the search index.

Logan extends the range of environmental observations well beyond ATB. The uncertainty over which organism contributed each sequence limits what we can say about paralogues within individual genomes. We would retain the run as the observation in Logan and report the proportion of runs separately from the proportion of assemblies in [genome collections](genomes.md). Counting both as genomes would inflate the apparent sample size and change the biological meaning of the result.
## Counting the cost of membership
The Python example estimates the space required for the two sets of representatives and the two membership tables ordered by cluster. The address in `description_url` leads to the authors’ current description on GitHub. Only the text of this page is read. The rows identify compressed files, with sizes reported in GiB or TiB. Converting each entry to bytes before addition avoids mixing the two units.

The example concerns the four products in the table above. If the authors change the table or add another group, an unexpected number of entries for either product will stop the calculation. In that case the published sizes above still describe the material we reviewed.

```python
from urllib.request import urlopen

# Read the current description of the protein collection, not the archives.
description_url = "https://raw.githubusercontent.com/IndexThePlanet/Logan/main/Proteins.md"
with urlopen(description_url, timeout=30) as response:
    lines = response.read().decode().splitlines()

# The first column names the file. Skip the separate index tables.
sizes = {}
for line in lines:
    if not line.startswith("| `logan50_"):
        continue
    columns = [cell.strip() for cell in line.strip("|").split("|")]
    name = columns[0].strip("`")
    if not name.endswith(".zst"):
        continue
    amount, unit = columns[2].split()
    sizes[name] = float(amount) * {"GiB": 2**30, "TiB": 2**40}[unit]

# Each product has a human-associated and a non-human-associated file.
total = 0
for suffix in ("_complete.fa.zst", "_complete_cluster-to-protein.tsv.zst"):
    pair = [value for name, value in sizes.items() if name.endswith(suffix)]
    if len(pair) != 2:
        raise ValueError("Check the two groups in the protein table")
    total += sum(pair)
    print(suffix, f"{sum(pair) / 2**30:,.1f} GiB")
# Disk manufacturers usually quote decimal terabytes.
print(f"Total {total / 10**12:.2f} TB")
```

The two membership tables occupy 1,041 GiB. In this selection about four fifths of the space goes to the information that connects a representative to individual records. A collection can thus appear small precisely because the information we need for comparisons among samples has been left out.
## Applications to environmental sampling and phylogenomics
The catalogue can record the range of environments in which a family occurs even when we know little about the organisms contributing it. The useful comparison here is between the environments represented in Logan runs and those represented by ATB isolates. A habitat common in Logan but absent from the isolate collection could reveal a gap in sampling. It would give no reason to infer that a particular organism carried the gene there.

For families that also have published trees with reliable assignments to organisms, **guenomu** can estimate the distribution of species relationships supported by isolates alone and by the wider set of described genomes. The difference between these estimates measures the sensitivity of the inference to taxon sampling when the family definitions are held fixed. A mixed run with no assignment of its copies to species can contribute to the map of habitats but cannot supply a species label for a gene tree. Assigning all copies to the organism named in the submission would turn uncertainty about their origin into apparent duplication.

**genefam-dist** can describe how a family relates to a common set of reference trees in the two published collections. The run and sample inventories provide an explanation for an important ambiguity. A family represented only by closely related isolates has few opportunities to distinguish the references. A larger distance in a tree that includes environmental genomes could arise because the newly represented lineages span a part of the phylogeny where the references disagree.

[Faith (1992)](https://doi.org/10.1016/0006-3207%2892%2991201-3) proposed quantifying phylogenetic diversity from the lengths of branches connecting a set of taxa. On a common reference phylogeny with meaningful branch lengths, this gives a separate description of how much evolutionary history the sampled taxa span. Many additional runs of one isolate can increase the number of records without adding any branch length. The distinction is especially relevant to Logan because its sampling unit is the run.
