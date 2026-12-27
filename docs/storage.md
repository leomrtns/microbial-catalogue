# Storing and retrieving sequences
It can take longer to read one gene from each of many isolates than to read a whole genome, even when the total number of bases is the same. We may be able to read the genome from one file in a single operation. If the genes are scattered across the disk, the head of a mechanical drive may have to move to a new position for nearly every sequence. On a laptop with an external hard disk we could spend much of the time waiting for these movements, known as *seeks*.
## Storage and access
Do we need to read the sequences at all? To count the copies of a gene family in a genome, we need to know which loci belong to that family. We could keep a local table with one row per annotated occurrence of a gene. From those rows we could find out which families are present or identify the locus corresponding to each tip of a gene tree. In the metadata pilot we keep similar records of associations in Parquet tables, separately from the sequence archives.

When we do need the coding DNA, we could read it from the assembly. We would have to keep the coordinates of the locus, the convention for numbering positions, the strand and the version of the annotation.

Another possibility is to keep a separate indexed collection of distinct coding sequences or proteins. We would spend more on storage but might need to open fewer archives to read all the members of one family. With either arrangement we still need to know where each sequence occurred.

We have yet to compare retrieval times on the laptop we intend to use. We also need to know how much free space we would need during conversion, when we may have both versions of the whole collection on disk.
## Tables, matrices and indexes
Suppose two groups have assigned a locus to different families. We would identify the locus by its position in a particular assembly and version of the annotation. In a second table we would record each group’s assignment to a family. If one group later revised its definition of that family, we could update the membership records and still recover the original annotation.

For a matrix of copy numbers, put the assemblies in rows and the families in columns. Choose a classification and count the distinct loci assigned to each family in each assembly. If we combined the two classifications before counting, we might count the same locus twice.

To record presence or absence, replace any positive count with a one and retain the zeroes. In both matrices, use a separate value for an assembly you could not assess. Entering a row of zeroes for a failed annotation would imply that you had looked for all the families and found none.

In a columnar format such as Parquet, values from the same column are stored together. With DuckDB ([Raasveldt and Mühleisen, 2019](#ref-raasveldt-2019)) we can read just the columns containing the identifiers and counts, skipping the sequence text. To retrieve a particular sequence we could use a separate index. For each distinct sequence we would record its location in a file. We would still consult the catalogue to find all the loci at which that sequence occurred.
## Compression and access
For release 0.2 of AllTheBacteria (ATB), the organisers used species assignments to help group similar assemblies with MiniPhy. When many genomes in a group share long stretches of sequence, the compressor can store a single copy of a stretch and refer to it repeatedly. The organisers chose the order of the genomes for compression. We would need independent evidence to interpret that order as a phylogeny.

In a pangenome mutation-annotated network (PanMAN), we can store reconstructed sequences and record the changes along each branch of a tree. For example, if all descendants inherited a change from a common ancestor, we can record the change once on the ancestral branch. To recover a particular copy of a gene we still need to know where the original locus lies in this representation.
## Where PanMAN fits
[Walia et al. (2026)](#ref-walia-2026) compared six collections, each confined to a single species. For their largest example they used closely related viral genomes. [Kramer et al. (2026, preprint)](#ref-kramer-2026) also used a vertebrate mitochondrial pangenome with 15,655 sequences from 7,893 species. They restricted the comparison across species to mitochondrial DNA. We still do not know how much space we would need for whole bacterial genomes from a similarly broad range of taxa.

We could keep PanMANs for some groups alongside the original ATB archives. Consider a gene family found in one well-sampled species and in several genera for which we have few genomes. Even if we had a PanMAN only for the first species, we would want to find all the occurrences of the family. Restricting the catalogue to genomes included in a PanMAN could leave out the less frequently sampled organisms.

The copies of a family found in many genera might be scattered across hundreds of archives. With Panmap, researchers use an index of short sequences to place sequencing reads in a PanMAN. Here we would already know the identifiers of the loci we want to retrieve. We cannot estimate how long that would take from the time required to place reads.
### Copies, paralogues and identity
Imagine two genomes with three copies each of a gene family. In one we find two copies of sequence X and one of Y. In the other we find one copy of X and two of Y. If we recorded only presence, total copy number or the names of the distinct sequences, we would describe these genomes in exactly the same way.

To distinguish them, we compare the **multiset of sequences within each family**. In a multiset we keep track of how many times each sequence occurs. For two genomes to have the same profile, the counts must agree for every sequence in every family we selected. If we cannot tell whether a copy is missing or the annotation is incomplete, we cannot establish whether the profiles agree.

What counts as a copy also depends on what we have stored. In a PanMAN we can represent a duplicated stretch of sequence as two copies of a block. A block may cross a gene boundary, and two copies may share a consensus sequence. With UniRef50 we group proteins by similarity. Neither the arrangement of the blocks nor membership of a protein cluster establishes whether two genes diverged through speciation or duplication. If we keep the original loci, we can reconsider their evolutionary history later.

For a fragmented assembly we would keep the original contig boundaries. Two genes may appear next to one another only because someone ordered the contigs by comparison with a reference. We would also distinguish an inferred ancestor from a sampled isolate with a recorded collection date. To link an assembly to a PanMAN we would need to identify the tip representing the isolate and relate positions in the PanMAN to the original contigs.

When comparing gene trees with guenomu or genefam-dist, we are interested in how the relationships among copies vary from one family to another. If we used the tree chosen to encode the pangenome for every family, we would count one estimate of their history many times. In each study we would keep a record of the locus represented by each tip, even when several tips share a sequence identifier.
### What would justify another copy on disk?
In the [AllTheBacteria storage example](genomes.md#storage-and-access), the compressed assemblies for release 0.2 occupy about 89 GB. The corresponding annotations from Bakta in JSON format occupy about 1.3 TB. Using decimal units, the assemblies account for about 6.4% of the combined size. Even if we halved the space needed for the assemblies, we would save only about 3.2% of the total. The next batch adds more annotations. If we also keep a PanMAN alongside the originals, we need extra space for it.

To compare storage options on the laptop we would store the same records in each format and time the same requests. A second read may be much faster if the operating system has kept the data in memory. We would therefore time the first read separately. We would also compare requests for equal amounts of sequence concentrated in one file or spread across many.

For each format we would measure the total space on disk, the time to build the archive and the maximum memory used during construction. Before accepting a smaller archive we would check that we could recover every copy of a gene and its original coordinates.

Would we save space by compressing the members of each family along a tree? For a short gene, little may remain to compress after we have removed duplicate sequences. We still have to store the tree, its labels and the changes along each branch.

A family of long sequences with many copies across diverse genomes would be worth examining, although the greater the divergence, the more changes we may have to record. We would compare the space required with that for a compressed file of distinct sequences. In both cases we would keep the same records of where the sequences occur.
## References
<a id="ref-kramer-2026"></a>Kramer et al. (2026). [Panmap and placement in a pangenome mutation-annotated network]. *bioRxiv, preprint, version 2*. [Source](https://www.biorxiv.org/content/10.64898/2026.03.29.711974v2)

<a id="ref-raasveldt-2019"></a>Raasveldt and Mühleisen (2019). DuckDB: an embeddable analytical database. *Proceedings of SIGMOD, 1981–1984*. [doi:10.1145/3299869.3320212](https://doi.org/10.1145/3299869.3320212)

<a id="ref-walia-2026"></a>Walia et al. (2026). [PanMAN and the representation of pangenomes by mutation-annotated networks]. *Nature Genetics*. [doi:10.1038/s41588-025-02478-7](https://doi.org/10.1038/s41588-025-02478-7)
