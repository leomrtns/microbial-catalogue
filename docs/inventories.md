# Reading public inventories
How many observations does a collection contain, and how much space would it take to preserve them? A researcher who counts files in a genome archive and one who counts samples in the same study may give very different answers. Even the cost of keeping one sequence per family depends on whether we want to recover the membership of each family.

The Logan collection ([Chikhi et al., 2024](#ref-chikhi-2024)) illustrates the cost of retaining membership. PanGBank ([Mainguy et al., 2026](#ref-mainguy-2026)) illustrates the distinction between families and their copies.

Six examples illustrate what we can learn from inventories and field definitions before opening an archive. Each calculation concerns a fixed edition of a published document. Verifying the inventory leaves two questions open. Are the archives intact, and how complete are the observations they contain?
## Reproducing the examples
The [inventory study](https://github.com/leomrtns/microbial-catalogue/blob/main/studies/inventories.py) checks six small text files against their SHA-256 digests. Each source link below identifies the repository, revision and path used for that example. The script fetches the corresponding text from GitHub. It follows no links inside the files. The source files remain with their publishers.

Run the following commands from the repository root with Python 3.11 or later. The two shell examples also use Bash and `awk`. The first command needs network access for missing files. The second verifies the local copies offline.

```sh
python3 studies/inventories.py --download
python3 studies/inventories.py
```

The inputs are in `local/inventories/`. To save the six examples below as separate scripts for inspection, add `--extract` to the second command. This prints the paths and leaves execution to the reader. Run each example from the repository root after reviewing it, for instance `python3 local/inventories/read-Proteins.py` for Logan50 or `bash local/inventories/read-metadata.sh` for the ocean inventory. The code in this chapter is the source of each example.

Checking the whole file before passing it to `awk` prevents a partial transfer from producing a plausible count. When reading a file directly from `curl` in Bash, `set -o pipefail` makes the pipeline report a transfer failure even if `awk` has already printed a result.

Each revision identifies the document used to obtain a result. Its date can differ from the release date of the collection. To revisit an example with a new release, retain the old revision and its checksums with the earlier edition of this chapter.
## What counts as an observation?
The label on a row can resolve an apparent discrepancy between two accounts of the same study. In other cases, the distinction lies in the way the authors have grouped the observations. The last two examples use field definitions to establish what a count or a date can mean.
### Cattle rumen
The [detailed manifest](https://github.com/vetgenomics/vetgenomics.github.io/blob/c41fc36f1cdd111da1bf896c070c5aeb34003240/metagenomics/stewart2019/metagenome_assemblies.md) for the second release of Rumen Uncultured Genomes (RUG2) distinguishes assemblies of single samples from co-assemblies of several samples. An animal can contribute material to both. The unit in the [assembly inventory](https://github.com/vetgenomics/vetgenomics.github.io/blob/c41fc36f1cdd111da1bf896c070c5aeb34003240/metagenomics/stewart2019/metagenome_assemblies.csv) is an assembly record.

Python reads the header to identify the columns. For each row, it removes surrounding spaces from the value in `assembly_type` and adds one to the corresponding count in `counts`. The first lines of output give each category and its frequency, in decreasing order. The last gives the total number of assembly records, including any repeats in the source table.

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

The 282 single-sample assemblies and six co-assemblies account for all 288 entries. Counting animals would require the original correspondence between the samples and their hosts.
### Reading an environmental catalogue
The Ocean Microbiomics Database (OMDB) reports several sizes for a collection of genes. The [inventory of OMDB 2.0](https://github.com/inspirewind/awesome-mag/blob/de1ab0cbaa0ad7e9a260be6aeacb70cf5479dac5/sources/omdb/metadata.yaml) used here dates from 4 November 2026. The release itself dates from 25 May 2025.

This short Bash example relies on the layout of that revision. In `awk`, `$1` and `$2` denote the first two fields on a line. The variable `name` holds the catalogue identifier. The pattern selects nucleotide (NT) and amino acid (AA) gene catalogues.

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

The example prints seven lines. The two unclustered catalogues share a bar because they describe the same 508,832,278 predictions. NR denotes a non-redundant catalogue at the stated threshold.

<figure class="comparison">
<figcaption>Entries in the OMDB 2.0 gene catalogues</figcaption>
<div style="--share: 100.000%"><span>Before clustering</span> <strong>508,832,278</strong></div>
<div style="--share: 63.947%"><span>NT NR100</span> <strong>325,384,975</strong></div>
<div style="--share: 20.251%"><span>NT NR95</span> <strong>103,044,829</strong></div>
<div style="--share: 49.037%"><span>AA NR100</span> <strong>249,518,434</strong></div>
<div style="--share: 5.672%"><span>AA NR50</span> <strong>28,862,112</strong></div>
<div style="--share: 3.605%"><span>AA NR30</span> <strong>18,342,415</strong></div>
</figure>

Distinct coding sequences can specify the same protein. At 100% identity, the protein catalogue contains 75,866,541 fewer entries than the nucleotide catalogue. Preserving the original gene occurrences lets us recover nucleotide variation and copy number. Original plot based on the [Sunagawa group’s OMDB 2.0](https://omdb.microbiomics.io/repository/ocean/suppl_info), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), using the inventory cited above.
### What PanGBank counts
The [PanGBank authors](https://github.com/labgem/PanGBank-api/blob/ca871c810a7c152a85e6bee3c48d1e85e8988baf/pangbank_api/models.py#L69-L130) record a genome’s contribution to each pangenome separately. A family with five copies in that genome contributes five genes, one family and one family in multiple copies. A split gene can also produce several predictions, so the authors report fragments separately.

The class `GenomeInPangenomeMetric` describes one genome in one pangenome. Python’s `ast` module reads the field declarations from the archived source as text without importing or running it. Removing the partition name from each field makes the sets of available measurements easier to compare.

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

For both cores the output lists counts of genes and families. For the persistent, shell and cloud partitions it also lists fragmented genes, families containing fragments and families in multiple copies. Subtracting the number of core families from the number of core genes gives the number of additional predictions in that genome. These predictions could all belong to one family or be distributed among several.

PanGBank can also [retain the source of each metadata value](https://github.com/labgem/PanGBank-api/blob/ca871c810a7c152a85e6bee3c48d1e85e8988baf/pangbank_api/models.py#L484-L517). This arrangement would let us keep different descriptions of the same specimen even when its gene complement is identical to that of another isolate.
### Country and year in the documentation
The [published schema](https://github.com/EBI-Metagenomics/amr-portal/blob/6e6a639e6e64db66b89ea3a79c258c83c4c89947/portal-static/src/content/database-schema.md) of the EMBL-EBI Antimicrobial Resistance Portal distinguishes the date of collection from the year of the testing standard. Each line of the printed table starts with a vertical border. The first three entries after that border give the field name, type and permission to leave a value missing.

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

All three fields allow missing values. The authors list `collection_date` as a number (`DOUBLE`) and the other two fields as text (`VARCHAR`). The type alone leaves the precision of the collection date unresolved. The year of the testing standard refers to the criteria used in interpretation and would be misleading as a substitute for a missing collection year.
## How much space does a collection need?
The units in a file inventory may differ from the decimal units on a disk label. A further distinction concerns the contents of the files. Retaining every link between a representative and its members can cost more space than storing the representatives themselves.
### Estimating archive size
The [inventory bundled with the AllTheBacteria (ATB) client](https://github.com/AllTheBacteria/atb-cli/blob/cce6a82ac6b1a878cb3efb54aa760c74895cbfca/testdata/atb_agc_files.tsv) lists the sizes of batches in the May 2025 collection. In this Bash example, the fifth field records the checksum supplied for a batch and the sixth gives its size. We sum the values in the units used by the publisher.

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

The inventory lists 1,268 files totalling 102,384.77 MB and includes a checksum for every file. This inventory covers more assemblies than the 89 GB archive for release 0.2. A checksum in this list establishes that the publisher supplied a value for the batch. To verify that batch we would need the corresponding archive.
### Counting the cost of membership
The [Logan protein release notes](https://github.com/IndexThePlanet/Logan/blob/e88be6b018c14222ee7a57451fd3be92fcae0672/Proteins.md) refer to contigs from accessions through December 2023. Logan50 includes a representative of each cluster of complete predicted proteins. Both directions of the membership table describe the same associations, but their compressed sizes differ. Grouping rows by cluster puts records that share a cluster identifier together.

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

Both selections include the human-associated and non-human-associated sets. Adding all predicted proteins to the larger selection would bring the total to about 3.35 TiB (3.68 TB), before allowing for indices, temporary files or the ATB archives.

The two file suffixes select representatives and the membership tables ordered by cluster. The figures use GiB and TiB, so the calculation converts each to bytes before addition. It stops if either product has an unexpected number of files.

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

The two files ordered by cluster occupy 1,041 GiB, about four fifths of the 1.40 TB needed for this selection. Most of this space goes to maintaining the link between each representative and the runs contributing proteins to its cluster.
## References
<a id="ref-chikhi-2024"></a>Chikhi et al. (2024). [Logan, assembled sequences from the Sequence Read Archive]. *bioRxiv, preprint*. [doi:10.1101/2024.07.30.605881](https://doi.org/10.1101/2024.07.30.605881)

<a id="ref-mainguy-2026"></a>Mainguy et al. (2026). [PanGBank, a database of microbial pangenomes]. *Nucleic Acids Research*. [doi:10.1093/nar/gkag948](https://doi.org/10.1093/nar/gkag948)
