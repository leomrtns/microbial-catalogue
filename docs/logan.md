# Logan and Logan50
In [Logan](https://github.com/IndexThePlanet/Logan/tree/e88be6b018c14222ee7a57451fd3be92fcae0672) the unit of observation is a sequencing run. One run can contain DNA from hundreds of organisms, and several runs can describe the same isolate. Logan extends the range of habitats we can study beyond the [AllTheBacteria isolates](genomes.md). Some of the two projects’ assemblies come from the same original reads.
## Coverage and access
[Chikhi et al. (preprint)](https://doi.org/10.1101/2024.07.30.605881) describe how the team assembled public DNA and RNA experiments from the Sequence Read Archive (SRA). A [unitig](https://github.com/IndexThePlanet/Logan/blob/e88be6b018c14222ee7a57451fd3be92fcae0672/Unitigs.md) follows an unbranched path through overlapping fragments. Longer [contigs](https://github.com/IndexThePlanet/Logan/blob/e88be6b018c14222ee7a57451fd3be92fcae0672/Contigs.md) span some of the branches that may arise from repeats, sequencing error or differences among organisms. The reported abundance of a unitig depends in part on sequencing depth. Estimating copy number in a genome also requires knowing which organism contributed the sequence.

The [Logan inventory](https://github.com/IndexThePlanet/Logan/blob/e88be6b018c14222ee7a57451fd3be92fcae0672/Stats-v1.2.md) covers public runs through December 2025. Compressed unitigs from 38.1 million runs occupy 4.58 PB. Compressed contigs from 37,377,661 runs occupy 684 TB. The authors report coverage of 99.5% for unitigs and 92.3% for contigs by volume of SRA sequence.

Institut Pasteur provides [anonymous access](https://github.com/IndexThePlanet/Logan/blob/e88be6b018c14222ee7a57451fd3be92fcae0672/SRA_list.md) to the compressed files on Amazon S3. The [AWS registry](https://github.com/awslabs/open-data-registry/blob/9e80aa3440d30163bb45dbfe3c39042e8eb22fdc/datasets/pasteur-logan.yaml) refers to [NCBI policy](https://www.ncbi.nlm.nih.gov/home/about/policies/) and the [NIH Genomic Data Sharing Policy](https://osp.od.nih.gov/scientific-sharing/genomic-data-sharing/). Permission to redistribute the complete set of linked records remains unclear.
## Run and sample metadata
The authors list an 11 GB compressed CSV of [run accessions and SRA metadata](https://github.com/IndexThePlanet/Logan/blob/e88be6b018c14222ee7a57451fd3be92fcae0672/SRA_list.md) for runs with unitigs and a smaller extract with taxonomic and library fields. They report [assembly statistics in Parquet](https://github.com/IndexThePlanet/Logan/blob/e88be6b018c14222ee7a57451fd3be92fcae0672/Stats-v1.2.md), including the number of contigs and their combined length. Both products identify runs by accession. The authors note that some runs lack statistics. Using the Parquet table alone to count runs would omit those records.

The classification of a mixed sample also affects coverage. In the [authors’ comparison](https://github.com/IndexThePlanet/Logan/blob/e88be6b018c14222ee7a57451fd3be92fcae0672/Stats-v1.md), two definitions of a metagenome gave 4.79 million and 5.87 million runs from the same December 2023 collection. The latter used the submitted organism description. In this subset alone the compressed contigs occupied 43.4 TB.

[Logan Search](https://github.com/IndexThePlanet/LoganSearch) indexes unitigs. Two matches in one run can come from different organisms. We would retain both observations at run level and use the sample accession to recognise repeated sequencing of the same material.
## Logan proteins
The [protein release](https://github.com/IndexThePlanet/Logan/blob/e88be6b018c14222ee7a57451fd3be92fcae0672/Proteins.md) covers **contigs through December 2023**. The authors subsequently [reported spurious repetitions and errors in the treatment of short branches](https://github.com/IndexThePlanet/Logan/blob/e88be6b018c14222ee7a57451fd3be92fcae0672/Stats-v1.1.md) in those contigs, a potential source of excess copies. The documentation still associates the protein clusters with the original contigs. The more recent run inventory includes two further years of submissions.

The authors selected proteins that Prodigal classified as complete and clustered them at 50% identity with MMseqs2. The human-associated and non-human-associated categories describe the samples. Logan50 and [UniRef50](families.md) draw on different protein collections and have separate membership criteria. To relate the two we need to know which proteins belong to each cluster.

| Product | Human-associated | Non-human-associated |
| --- | ---: | ---: |
| All predicted proteins | 283 GiB | 1.8 TiB |
| Logan50 representatives | 5.5 GiB | 253 GiB |
| Protein to cluster | 347 GiB | 1.1 TiB |
| Cluster to protein | 235 GiB | 806 GiB |

The two membership tables describe the same associations in opposite orders. The first groups records by protein identifier and the second by cluster. The authors also supply indices for the compressed tables and group the protein sequences by cluster. This arrangement is particularly relevant on a USB disk, where opening many small files is expensive. The association table can describe membership independently of the underlying sequences.

<figure class="comparison">
<figcaption>Compressed space occupied by two selections from Logan50</figcaption>
<div style="--share: 19.892%"><span>Representatives only</span> <strong>258.5 GiB</strong></div>
<div style="--share: 100.000%"><span>With cluster membership</span> <strong>1,299.5 GiB</strong></div>
</figure>

Both selections include the human-associated and non-human-associated sets. Adding all predicted proteins to the larger selection would bring the total to about 3.35 TiB (3.68 TB), before allowing for indices, temporary files or the ATB archives.
## Counting the cost of membership
The Python example reads the size table in the authors’ current [protein release notes](https://github.com/IndexThePlanet/Logan/blob/e88be6b018c14222ee7a57451fd3be92fcae0672/Proteins.md). The variable `description_url` gives the address of the Markdown source. The two file suffixes select representatives and the membership tables ordered by cluster. The figures use GiB and TiB, so the calculation converts each to bytes before addition. It stops if either product has an unexpected number of files.

```python
from urllib.request import urlopen

# Read the current description of the protein collection.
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

The two membership tables occupy 1,041 GiB, about four fifths of the 1.40 TB needed for this selection. Most of this space goes to maintaining the link between each representative and the runs contributing proteins to its cluster.
## Applications to environmental sampling and phylogenomics
By comparing the habitats represented in Logan runs with those represented by ATB isolates, we can identify environments where our isolate catalogue has little coverage. For samples with several runs, the number of distinct samples provides a second measure of coverage.

For families with published trees and reliable assignments of the copies to species, **guenomu** can estimate how the support for particular clades changes when environmental genomes supplement isolates. We would compare the relationships among taxa shared by both studies. Treating every copy from a mixed sample as belonging to the named organism could introduce apparent duplications.

**genefam-dist** can compare trees for the same family with a common set of reference trees. A larger distance after adding environmental genomes may reflect the inclusion of taxa whose positions differ between the references. [Faith’s phylogenetic diversity](https://doi.org/10.1016/0006-3207%2892%2991201-3) measures the branch length spanned by the sampled taxa on a reference phylogeny. Additional runs of one isolate add to the run count while leaving that branch length unchanged.
