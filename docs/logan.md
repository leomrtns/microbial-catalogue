# Logan and Logan50
Logan is the strongest alternative considered here for extending the catalogue beyond bacterial isolates. It also illustrates why the unit of observation matters. In AllTheBacteria (ATB) we start with a bacterial assembly. In Logan we start with a sequencing run. A single environmental run can contain DNA from hundreds of organisms, while a laboratory may have sequenced one isolate in several runs.
## What Logan covers
[Chikhi et al.](https://doi.org/10.1101/2024.07.30.605881) describe the original project in *Logan: Planetary-Scale Genome Assembly Surveys Life’s Diversity*. The [authors’ documentation](https://github.com/IndexThePlanet/Logan/tree/e88be6b018c14222ee7a57451fd3be92fcae0672) and the [AWS registry entry](https://github.com/awslabs/open-data-registry/blob/9e80aa3440d30163bb45dbfe3c39042e8eb22fdc/datasets/pasteur-logan.yaml) cite versions of the bioRxiv preprint. Release dates and sizes below come from the separate release notes. The AWS description still refers to the 2023 collection.

The team assembled public records from the Sequence Read Archive (SRA), including DNA and RNA experiments across the domains of life. Logan and ATB draw on some of the same submissions to the international nucleotide archives. The Logan authors describe assembling the reads themselves. We therefore regard Logan as an independent reanalysis of partly overlapping material. An assembly obtained twice from the same reads contributes no new sampling event.

Logan distributes two representations of each run where available. A [unitig](https://github.com/IndexThePlanet/Logan/blob/e88be6b018c14222ee7a57451fd3be92fcae0672/Unitigs.md) follows an unbranched path in a graph of overlapping sequence fragments. At a branch, alternative paths can reflect variation among organisms, sequencing errors or repeats. The shorter paths retain more of these alternatives. In making longer [contigs](https://github.com/IndexThePlanet/Logan/blob/e88be6b018c14222ee7a57451fd3be92fcae0672/Contigs.md), the authors resolve or remove some of them. This choice matters if a small difference between two copies is precisely what interests us.

The distinction also affects the meaning of abundance. The authors report approximate mean counts of short sequence fragments along a unitig. Repeated sequencing of the same material increases those counts. Neither the number of unitigs nor their reported abundance tells us how many copies of a gene occurred in one genome.
## Releases and corrections
| Release | SRA cut-off | Runs with unitigs | Runs with contigs | Compressed unitigs | Compressed contigs |
| --- | --- | ---: | ---: | ---: | ---: |
| [v1](https://github.com/IndexThePlanet/Logan/blob/e88be6b018c14222ee7a57451fd3be92fcae0672/Stats-v1.md) | 10 Dec 2023 | 27.3 million | 26.8 million | 2.18 PB | 385 TB |
| [v1.1](https://github.com/IndexThePlanet/Logan/blob/e88be6b018c14222ee7a57451fd3be92fcae0672/Stats-v1.1.md) | 10 Dec 2023 | unchanged | 26,788,835 | unchanged | 315 TB |
| [v1.2](https://github.com/IndexThePlanet/Logan/blob/e88be6b018c14222ee7a57451fd3be92fcae0672/Stats-v1.2.md) | 31 Dec 2025 | 38.1 million | 37,377,661 | 4.58 PB | 684 TB |

On 29 January 2025 the team replaced the original contigs. They had found spurious repetitions within some contigs and errors in the way short branches were removed. The unitigs and the period of sampling stayed the same. The change in storage from 385 to 315 TB thus reflects a revision to the assembly. Apparent gains or losses of repeated sequence between these versions merit particular caution.

Version 1.2, released on 21 April 2026, added runs from 2024 and 2025. The reported coverage of 99.5% for unitigs and 92.3% for contigs refers to the volume of SRA sequence data. Neither percentage measures the proportion of bacterial species represented, or the probability of recovering a particular family.

Even the v1 subset labelled as metagenomes occupied 43.4 TB of compressed contigs. The authors counted 4.79 million metagenomes by one definition and 5.87 million by another that used the submitted organism description. A comparison of environments would have to specify how the libraries were classified. The field chosen to define a metagenome changes the population under study.
## Logan proteins
The [protein release](https://github.com/IndexThePlanet/Logan/blob/e88be6b018c14222ee7a57451fd3be92fcae0672/Proteins.md) is of more immediate interest for this project. The authors predicted proteins on **v1.0 contigs**, with a December 2023 cut-off. This predates the corrections in v1.1. They clustered proteins classed as complete by Prodigal at 50% identity with MMseqs2. Their documentation distinguishes human-associated from non-human-associated accessions. Those labels describe the source material. They do not identify the organism that encoded each protein.

The table gives the compressed sizes quoted by the authors. The last two rows describe the same associations ordered in opposite directions.
| Product | Human-associated | Non-human-associated |
| --- | ---: | ---: |
| All predicted proteins | 283 GiB | 1.8 TiB |
| Logan50 representatives | 5.5 GiB | 253 GiB |
| Protein to cluster | 347 GiB | 1.1 TiB |
| Cluster to protein | 235 GiB | 806 GiB |

There are two quite different reasons to keep a membership table. Starting with a protein, we may want to know the cluster to which the authors assigned it. Starting with a cluster, we may want to count its distinct source records. The authors supply indexed, compressed tables for both questions. They also group the protein sequences by cluster. This is a useful precedent for keeping the catalogue separate from the sequences, particularly on a disk where opening many small files is expensive.

Together the two sets of representatives occupy 258.5 GiB. Adding the two cluster-to-protein tables brings the total to about 1.27 TiB, or 1.40 TB in decimal units. Adding all predicted proteins to that selection brings it to about 3.35 TiB, or 3.68 TB. These estimates use the published rounded figures and exclude indices, temporary files and the existing ATB collection. No transfer speed or working space has been measured. The smaller selection fits the proposed budget of a few terabytes. It lacks the sequences of most individual members.

A Logan50 representative cannot stand for the sequence of every member in a study of exact identity. A protein fragmented at a contig boundary may also be missing from the set classed as complete. Finally, [UniRef50](families.md) and Logan50 have different source populations and rules for admitting proteins. The shared number in their names gives us no correspondence between their identifiers. We have no evidence from the protein release notes that the authors revised the clusters after replacing the contigs.
## Metadata and search
The [accession inventory](https://github.com/IndexThePlanet/Logan/blob/e88be6b018c14222ee7a57451fd3be92fcae0672/SRA_list.md) is a much smaller resource. The authors report an 11 GB compressed CSV for v1.2 containing the SRA metadata available to them for runs with unitigs. They also describe a smaller selection of taxonomic and library fields. An organism name supplied for a mixed sample may describe the habitat or community as a whole.

The separate v1.2 Parquet table contains assembly statistics such as total sequence length and number of contigs. The authors warn that some accessions present in Logan are absent from the statistics. There are thus at least three populations to distinguish when reporting coverage, namely runs in the inventory, runs with contigs and runs with statistics. None of these lists establishes the completeness of sample geography or collection dates.

[Logan Search](https://github.com/IndexThePlanet/LoganSearch) is a public search service based on an index of unitigs. A match indicates that a run may contain the query. It does not establish which member of a community contributed the sequence. Even two genuine matches in one run may come from different organisms. The service description does not establish that its index and the downloadable v1.2 inventory have identical coverage.
## Access and interpretation
Institut Pasteur distributes compressed files in bulk through the AWS Registry of Open Data. The registry refers users to [NCBI policy](https://www.ncbi.nlm.nih.gov/home/about/policies/) and the [NIH Genomic Data Sharing Policy](https://osp.od.nih.gov/scientific-sharing/genomic-data-sharing/). Public access alone does not establish unrestricted rights to redistribute all linked sample information. We checked the release documentation and registry entry. We did not test the file service or the search index.

For questions about the distribution of a family among environmental samples, Logan extends the range of observations well beyond ATB. For a question about paralogues within individual genomes, the uncertainty over which organism contributed each sequence is decisive. We would retain the run as the observation in Logan and report the proportion of runs separately from the proportion of assemblies in [genome collections](genomes.md). Counting both as genomes would inflate the apparent sample size and change the biological meaning of the result.
