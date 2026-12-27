# Reading public inventories
How much can we learn about a collection before downloading its sequences? In this chapter we use the lists of files and descriptions of database fields that researchers publish alongside their data. You can repeat all six examples independently of the software we used to import metadata.

In the inventory for a study of the microbes in the rumen of cattle, we counted 288 assemblies. How many animals did the researchers sample? They combined samples for some of the assemblies and could have used material from one animal in several assemblies. We therefore cannot infer the number of animals from the number of assemblies.

When we decide what we want to count, we also have to consider what information to keep. The authors of Logan ([Chikhi et al., 2024](#ref-chikhi-2024)) chose one protein sequence to represent each cluster of similar proteins. From the representatives alone we could count the clusters, but we could no longer count the proteins in each one. In Logan50, the list of cluster members takes up more space than the sequences chosen to represent the clusters.

There is a similar distinction between the number of gene families in a genome and the number of copies of their genes. In PanGBank ([Mainguy et al., 2026](#ref-mainguy-2026)), the authors report both counts for each genome.

For the six examples below we used published inventories and definitions of database fields. We give the exact revision of each document so that you can repeat the calculations without downloading the sequence archives. From the inventories alone we cannot tell whether the archives are intact or how completely the authors recorded the observations.
## Reproducing the examples
We used six small text files, one for each example. The GitHub links in this chapter specify which version of each file to obtain from the publishers. The [script for the six examples](https://github.com/leomrtns/microbial-catalogue/blob/main/experiments/inventories.py) uses these links and ignores any links within the downloaded files. For each file, the script calculates a checksum (a SHA-256 digest) and compares it with the value we recorded for that version. If the checksums differ, the script stops.

Run these commands from the repository root with Python 3.11 or later. With `--download`, the script fetches any missing files from GitHub before checking them. Without that option you can repeat the checks offline. You will also need Bash and `awk` for the two shell examples.

```sh
python3 experiments/inventories.py --download
python3 experiments/inventories.py
```

The script saves the six files in `local/inventories/`. You can copy the code for each example directly from this chapter. Alternatively, add `--extract` to the second command to save all six examples as scripts in the same directory. You will see the path to each script. Read the code before you run it. For instance, from the repository root, run `python3 local/inventories/read-Proteins.py` for Logan50 or `bash local/inventories/read-metadata.sh` for the ocean inventory.

If a transfer stops halfway through a table, `awk` may still print a plausible count for the rows it received. Compare the checksum of the complete file with the expected value before counting. If you read directly from `curl` in Bash, use `set -o pipefail` so that you can detect a failed transfer even if `awk` has already printed a result.

The date of an inventory can differ from the release date of the collection it describes. When you repeat an example for a new release, keep the revision and checksums for the previous one with the corresponding edition of this chapter.
## What counts as an observation?
Before comparing two published totals, find out what each author counted. In the cattle example we can read the type of assembly from each row. In the ocean catalogue we also need to know how the authors grouped the sequences. For PanGBank and the Antimicrobial Resistance Portal we look at how the authors defined individual fields to see what we can infer from a count or a date.
### Cattle rumen
For the second release of Rumen Uncultured Genomes (RUG2), the researchers assembled the sequences from some samples separately. They also assembled sequences from several samples together (co-assembly). They describe both procedures in the [detailed manifest](https://github.com/vetgenomics/vetgenomics.github.io/blob/c41fc36f1cdd111da1bf896c070c5aeb34003240/metagenomics/stewart2019/metagenome_assemblies.md). Each row in the [assembly inventory](https://github.com/vetgenomics/vetgenomics.github.io/blob/c41fc36f1cdd111da1bf896c070c5aeb34003240/metagenomics/stewart2019/metagenome_assemblies.csv) refers to one assembly. Material from the same animal could occur in both a single-sample assembly and a co-assembly.

Use the column names in the first line of the file to find `assembly_type`. In the Python example below, we strip spaces from either end of each label and record its frequency in `counts`. The first lines of output list the categories in decreasing order of frequency. On the last line we print the number of assembly records, including any repeated rows in the source table.

```python
import csv
from collections import Counter

# Use the column names from the original CSV header.
path = "local/inventories/metagenome_assemblies.csv"
with open(path, encoding="utf-8", newline="") as source:
    rows = csv.DictReader(source)
    # Count assembly records by type, ignoring whitespace around each label.
    counts = Counter(row["assembly_type"].strip() for row in rows)
# Report common categories first, then the total across all categories.
for category, count in counts.most_common():
    print(category, count)
print("Assemblies", sum(counts.values()))
```

We counted 282 single-sample assemblies and six co-assemblies among the 288 entries. To count the animals, we still need the original records linking each sample to its host.
### Reading an environmental catalogue
For each predicted gene in the Ocean Microbiomics Database (OMDB), the authors provide both the nucleotide sequence and the amino acid sequence of the protein it encodes. For each type of sequence, we can count the predictions individually or count groups of similar sequences. We used the [inventory of OMDB 2.0](https://github.com/inspirewind/awesome-mag/blob/de1ab0cbaa0ad7e9a260be6aeacb70cf5479dac5/sources/omdb/metadata.yaml) dated 4 November 2026. The authors released OMDB 2.0 on 25 May 2025.

In this revision of the inventory, the catalogue identifier appears on a line beginning with `catalog:`. The number of entries follows on a separate line. In `awk`, `$1` and `$2` refer to the first two fields on a line. We save the identifier in `name` until we reach the entry count. We print the count only for gene catalogues whose identifiers contain `_NT_G_` (nucleotide) or `_AA_G_` (amino acid).

```bash
awk '
  # Remember the name of the catalogue until its entry count appears.
  $1 == "catalog:" {name = $2}

  # Keep only the nucleotide and amino acid gene catalogues.
  $1 == "entries:" && name ~ /_(NT|AA)_G_/ {
    print name, $2
    name = ""
  }' local/inventories/metadata.yaml
```

The script prints seven lines. In the figure we use a single bar for the two catalogues before clustering because both contain the same 508,832,278 predictions. NR stands for non-redundant. The number after NR gives the percentage identity at which the authors grouped the sequences.

<figure class="comparison">
<figcaption>Entries in the OMDB 2.0 gene catalogues</figcaption>
<div style="--share: 100.000%"><span>Before clustering</span> <strong>508,832,278</strong></div>
<div style="--share: 63.947%"><span>NT NR100</span> <strong>325,384,975</strong></div>
<div style="--share: 20.251%"><span>NT NR95</span> <strong>103,044,829</strong></div>
<div style="--share: 49.037%"><span>AA NR100</span> <strong>249,518,434</strong></div>
<div style="--share: 5.672%"><span>AA NR50</span> <strong>28,862,112</strong></div>
<div style="--share: 3.605%"><span>AA NR30</span> <strong>18,342,415</strong></div>
</figure>

Different nucleotide sequences can encode the same protein. Even when the authors grouped only sequences with 100% identity, they obtained 75,866,541 fewer entries for proteins than for nucleotides. To study variation in the nucleotide sequences or to count copies, we would need to keep a record of each occurrence of a gene.

We plotted the counts in the inventory cited above for the [Sunagawa group’s OMDB 2.0](https://omdb.microbiomics.io/repository/ocean/suppl_info), distributed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
### What PanGBank counts
The [PanGBank authors](https://github.com/labgem/PanGBank-api/blob/ca871c810a7c152a85e6bee3c48d1e85e8988baf/pangbank_api/models.py#L69-L130) record separate counts for each genome in each pangenome. Suppose one genome contains five copies of a gene from a single family. We would count five genes and one family. We would also count that family once among the families with multiple copies. Several predictions can be fragments of a single gene, so the authors also record the number of fragments.

To see which counts are available, we can read the field names in `GenomeInPangenomeMetric`, the Python class for one genome in one pangenome. We use Python’s `ast` module to read the declarations as text without importing or running the PanGBank code. In field names such as `exact_core_genes`, the prefix `exact_core_` identifies the set of families. We remove the prefixes when printing the field names so that we can compare the fields for the different sets.

```python
import ast
from pathlib import Path

# Parse declarations only. No PanGBank installation is required.
definitions = ast.parse(Path("local/inventories/models.py.txt").read_bytes())

# Find the record describing a genome’s contribution to one pangenome.
classes = {c.name: c for c in definitions.body if isinstance(c, ast.ClassDef)}
record = classes["GenomeInPangenomeMetric"]
fields = [f.target.id for f in record.body if isinstance(f, ast.AnnAssign)]

# Remove the partition prefix to make the lists comparable.
for group in ("exact_core", "soft_core", "persistent", "shell", "cloud"):
    prefix = group + "_"
    print(group, [name[len(prefix):] for name in fields if name.startswith(prefix)])
```

A family belongs to the exact core if it occurs in every genome. In the soft core, some absences are allowed. For each definition the authors record how many core genes and how many core families occur in each genome. Subtracting the family count from the gene count gives the number of additional predictions beyond one per family. These could all belong to one family or be distributed among several.

The authors also group families according to how widely they occur and which genes lie next to them. For each of these groups (persistent, shell and cloud), the authors record three further counts. They count fragmented genes, families that contain fragments and families with more than one copy.

In PanGBank we can also [record the source of each metadata value](https://github.com/labgem/PanGBank-api/blob/ca871c810a7c152a85e6bee3c48d1e85e8988baf/pangbank_api/models.py#L484-L517). If two authors describe the same specimen differently, we could keep both descriptions and identify who supplied each one. We could also distinguish that specimen from another isolate with the same set of genes.
### Country and year in the documentation
In the EMBL-EBI Antimicrobial Resistance Portal, the authors distinguish the date of collection from the year of the standard used to interpret a test. We compared these two fields with the country of isolation in the [published table definitions](https://github.com/EBI-Metagenomics/amr-portal/blob/6e6a639e6e64db66b89ea3a79c258c83c4c89947/portal-static/src/content/database-schema.md). There, a vertical line marks the left edge of each row. We read the first three cells to find the field name, the type of value it contains and whether that value may be missing.

```python
from pathlib import Path

# Read only the published table definitions.
schema = Path("local/inventories/database-schema.md")
lines = schema.read_text(encoding="utf-8").splitlines()

# Compare the two dates with the country field in the same table.
fields = {"collection_date", "testing_standard_year", "isolation_country"}
for line in lines:
    cells = [cell.strip() for cell in line.split("│")[1:4]]
    if len(cells) == 3 and cells[0] in fields:
        name, kind, nullable = cells
        print(name, kind, nullable)
```

The authors allow missing values in all three fields. They store `collection_date` as a number (`DOUBLE`) and the other two fields as text (`VARCHAR`). From the type alone, we cannot tell how precisely anyone recorded the collection date. If the year of collection is missing, we cannot substitute the year of the testing standard. That year refers to the criteria used to interpret the test.
## How much space does a collection need?
When estimating how much disk space you need, check the units in the inventory. Disk manufacturers usually quote capacity in decimal units. Some publishers give file sizes in binary units. Then decide which files you need. For instance, if you want to find every protein in a cluster, allow space for the list of members as well as the representative sequence.
### Estimating archive size
For the May 2025 collection, we used the [file inventory distributed with the AllTheBacteria (ATB) client](https://github.com/AllTheBacteria/atb-cli/blob/cce6a82ac6b1a878cb3efb54aa760c74895cbfca/testdata/atb_agc_files.tsv). The publishers give a checksum for each batch in the fifth column and its size in the sixth. In the Bash example below we add the sizes in the units the publishers used and count the rows with a checksum.

```bash
# Read tab-separated fields with a decimal point.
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
  }' local/inventories/atb_agc_files.tsv
```

We counted 1,268 files with a total reported size of 102,384.77 MB. The publishers included a checksum for every file. The May collection includes more assemblies than the 89 GB archive for release 0.2. To check whether we had received a complete copy of any particular batch, we would have to calculate the checksum of the archive itself and compare it with the published value.
### Counting the cost of membership
The Logan authors predicted protein sequences from contigs, the continuous stretches of sequence they had assembled from the reads. They included accessions available through December 2023. For Logan50 they grouped the proteins predicted to be complete into clusters and chose one representative per cluster. In the [Logan protein release notes](https://github.com/IndexThePlanet/Logan/blob/e88be6b018c14222ee7a57451fd3be92fcae0672/Proteins.md) they give the compressed sizes of the sequence files and of two versions of the table of cluster members.

In one version the authors list the cluster for each protein, in order of protein name. In the other they list the proteins in each cluster, so that rows with the same cluster identifier occur together. The two versions describe the same associations but differ in size after compression.

| Product | Human-associated | Non-human-associated |
| --- | ---: | ---: |
| All predicted proteins | 283 GiB | 1.8 TiB |
| Logan50 representatives | 5.5 GiB | 253 GiB |
| Protein to cluster | 347 GiB | 1.1 TiB |
| Cluster to protein | 235 GiB | 806 GiB |

<figure class="comparison">
<figcaption>Compressed space occupied by two selections from Logan50</figcaption>
<div style="--share: 19.892%"><span>Representatives only</span> <strong>258.5 GiB</strong></div>
<div style="--share: 100.000%"><span>With cluster membership</span> <strong>1,299.5 GiB</strong></div>
</figure>

For both bars we added the file sizes for the human-associated and non-human-associated sets. For the second bar we also included the two tables ordered by cluster. If we kept the sequences of all the predicted proteins as well, we would need about 3.35 TiB (3.68 TB) before allowing for indices, temporary files or the ATB archives.

The Python example below uses the endings of the file names to select the representatives and the tables ordered by cluster. The authors give some sizes in gibibytes (GiB) and others in tebibytes (TiB). We convert each size to bytes before adding them. We expect two files for each product, one for each set. If the number of files differs, the script stops.

```python
from pathlib import Path

# Read the same release notes even if the default branch changes.
lines = Path("local/inventories/Proteins.md").read_text(encoding="utf-8").splitlines()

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

Together, the two files ordered by cluster occupy 1,041 GiB, about four fifths of the 1.40 TB needed for the representatives and their membership tables. Most of the space would therefore go to storing the links between the representatives and the proteins from individual sequencing runs.
### Planning for a 6 TB disk
Could we keep the original files on a 6 TB external disk while converting them to another format? To estimate how much space we would need, we used project documentation and inventories available by 15 December 2026. For this comparison we considered files available without personal credentials and excluded those with known restrictions on reuse. We could estimate their sizes without downloading complete assemblies or annotations.

For the metadata alone, add the [listed sizes](databases.md#storage-on-a-laptop) of the tables from OMDB (8 MB) and Genomes from Earth’s Microbiomes (12.4 MB) to the size of the [Forde group’s compressed ATB export](results.md#reproducing-the-counts) (12.1 MB). The total comes to about 33 MB.

For the protein sequences and annotations, add the 1.40 TB calculated above for Logan50 to the 1.6 TB reported for the Bakta annotations of ATB release 0.2 and the August 2024 increment. A second copy of the same size would bring the total to about 6 TB. That would leave us practically no room for the assemblies, the catalogue itself or any temporary files. The actual space needed during conversion would depend on the output format.
## References
<a id="ref-chikhi-2024"></a>Chikhi et al. (2024). [Logan, assembled sequences from the Sequence Read Archive]. *bioRxiv, preprint*. [doi:10.1101/2024.07.30.605881](https://doi.org/10.1101/2024.07.30.605881)

<a id="ref-mainguy-2026"></a>Mainguy et al. (2026). [PanGBank, a database of microbial pangenomes]. *Nucleic Acids Research*. [doi:10.1093/nar/gkag948](https://doi.org/10.1093/nar/gkag948)
