# Storing and retrieving sequences
A researcher studying gene order may want all the genes on one chromosome. A colleague comparing members of a gene family may want one gene from each of many organisms. How should the curator of a catalogue store the sequences so that both researchers can find what they need?

It can take longer to read one gene from each of many isolates than to read a whole genome, even when the total number of bases is the same. We may be able to read the genome from one file in a single operation. If the genes are scattered across a mechanical disk, the head of the drive may have to move to a new position for nearly every sequence. We may spend much of the time waiting for these movements, known as *seeks*.

To understand the cost of retrieving a sequence, we need to distinguish finding its position in a file from reading the sequence itself. An index may tell us exactly where to look. If many related genomes are compressed together, we may still have to read parts of several genomes to recover a single gene.
## Storage and access
Do we need to read the sequences at all? To count the copies of a gene family in a genome, it is enough to know which loci, or positions in the genome, have been assigned to that family. We can keep a table with one row per annotated occurrence of a gene, separate from the archive of sequences. From those rows we can find out which families are present. If the authors of a gene tree have recorded the identifiers of the copies they used, we can also identify the locus corresponding to each tip of the tree.

When we do need the coding DNA, one possibility is to read it from the assembly. To find the correct sequence we need the coordinates of the locus and the convention for numbering positions. We also need to know the strand and which versions of the assembly and annotation the coordinates refer to.

Another possibility is to keep a separate collection of distinct coding sequences or proteins, with an index of their locations in the files. We would spend more on storage but might need to open fewer archives to read all the members of a family. With either arrangement we still need to know where each sequence occurred in the genomes.

Space can be particularly scarce during a change of format. Even if there is ample room for either version of the archive, there may be too little for the original files and the new files together.
## Tables, matrices and indexes
Suppose two groups have assigned a locus to different families. In one table we can identify the locus by its position in a particular assembly and version of the annotation. In a second table we can record each group’s assignment to a family, using the same identifier for the locus in both tables. If one group later revises its definition of the family, only the second table needs a new version.

We can summarise the assignments for one classification in a matrix of copy numbers, with one row per assembly and one column per family. Each entry is the number of distinct loci assigned to that family in that assembly. If we combined the two classifications before counting, we might count the same locus twice.

For a matrix of presence and absence we replace positive counts with a one and retain the zeroes. In both matrices we need a separate value for an assembly we could not assess. A row of zeroes for a failed annotation would imply that we had looked for all the families and found none.

In a columnar format such as Parquet, values from the same column are stored together. With DuckDB ([Raasveldt and Mühleisen, 2019](#ref-raasveldt-2019)) we can read just the columns containing the identifiers and counts, skipping the sequence text.

An index of the sequence file serves a different purpose. Each entry relates a sequence identifier to the position in the file where the sequence is stored. We may find only one entry for a sequence that occurs at many loci. To identify all those loci we need the table of occurrences.
## Compression and access
For release 0.2 of AllTheBacteria (ATB), the organisers used species assignments to help group similar assemblies with MiniPhy. When many genomes in a group share long stretches of sequence, it is possible to store a stretch once and refer to it repeatedly. The organisers chose the order of the genomes for compression. We would need independent evidence to interpret that order as a phylogeny.

In a pangenome mutation-annotated network (PanMAN), we can store reconstructed sequences and record the changes along each branch of a tree. For example, if all descendants inherited a change from a common ancestor, we can record the change once on the ancestral branch. To recover a particular copy of a gene we still need to know where the original locus lies in this representation.
## Where PanMAN fits
[Walia et al. (2026)](#ref-walia-2026) compared six collections, each confined to a single species. For their largest example they used closely related viral genomes. [Kramer et al. (2026, preprint)](#ref-kramer-2026) also used a vertebrate mitochondrial pangenome with 15,655 sequences from 7,893 species. They restricted the comparison across species to mitochondrial DNA. From these comparisons alone we cannot estimate the space required for whole bacterial genomes from a similarly broad range of taxa.

A catalogue can refer to several kinds of archive. Consider a gene family found in one well-sampled species and in several genera for which there are few genomes. The curators might keep a PanMAN for the first species alongside the original ATB archives. A reader interested in the distribution of that family would still need to know where it occurred in the less frequently sampled organisms. Restricting the catalogue to genomes included in a PanMAN could leave those organisms out.

The copies of a family found in many genera might be scattered across hundreds of archives. How long would it take to retrieve their sequences if we knew the identifiers of all the loci? With Panmap, researchers use an index of short sequences to place sequencing reads in a PanMAN. Measurements of the time required to place reads tell us little about the time it would take to look up known loci.
### Copies, paralogues and identity
Imagine two genomes with three copies each of a gene family. In one we find two copies of sequence X and one of Y. In the other we find one copy of X and two of Y. If we recorded only presence, total copy number or the names of the distinct sequences, we would describe these genomes in exactly the same way.

To distinguish them, we compare the **multiset of sequences within each family**. In a multiset we keep track of how many times each sequence occurs. For two genomes to have the same profile, the counts must agree for every sequence in every family we selected. If we cannot tell whether a copy is missing or the annotation is incomplete, we cannot establish whether the profiles agree.

Not every repeated block of sequence represents a repeated gene. In a PanMAN we can represent a duplicated stretch of sequence as two copies of a block. A block may cross a gene boundary, and two copies may share a consensus sequence. In UniRef50, researchers group proteins by similarity. Neither the arrangement of the blocks nor membership of a protein cluster establishes whether two genes diverged through speciation or duplication. When two genes diverged through duplication, we call them *paralogues*. By retaining the original loci we can reconsider their evolutionary history later.

In a fragmented assembly, each continuous stretch of assembled sequence is called a *contig*. Two genes may appear next to one another only because someone ordered the contigs by comparison with a reference. To recover the original observations from a PanMAN we need to identify the tip representing each sampled isolate and relate positions in the PanMAN to positions on the original contigs. The collection date of an isolate belongs to that observation, even if its sequence is identical to one reconstructed for an ancestor.

A related question arises when we compare gene trees. How much do relationships among copies vary from one family to another? To investigate this with guenomu or genefam-dist we would need trees inferred separately for different families. If we used the tree chosen to encode the pangenome for every family, we would count one estimate of their history many times. For each tree we need to know which locus each tip represents, even when several tips share a sequence identifier.
### What would justify another copy on disk?
In the [AllTheBacteria storage example](genomes.md#storage-and-access), the compressed assemblies for release 0.2 occupy about 89 GB. The corresponding annotations from Bakta in JSON format occupy about 1.3 TB. Using decimal units, the assemblies account for about 6.4% of the combined size. Even if we halved the space needed for the assemblies, we would save only about 3.2% of the total. The August 2024 increment includes further annotations. A PanMAN stored alongside the original assemblies would take up additional space.

To compare the time it takes to retrieve sequences from two archives we need to make the same requests for the same records in each format. A second read may be much faster if the operating system has kept the data in memory. For this reason it is important to time the first read separately. We can also return to the two researchers’ requests. How long does it take to read the same amount of sequence from one file and from many?

The cost of building the archive matters as well as the space it occupies on disk. For a collection that changes frequently, the time and the peak memory needed to construct a smaller archive may outweigh the savings in space. Any comparison also depends on being able to recover every copy of a gene and its original coordinates.

Would we save space by compressing the members of each family along a tree? For a short gene, little may remain to compress after we have removed duplicate sequences. We still have to store the tree, its labels and the changes along each branch.

For a family of long sequences with many copies across diverse genomes, we might save more space. But the more the copies have diverged, the more changes we may have to record. To judge whether we have gained anything by storing the tree, we can compare the size of the archive with that of a compressed file of distinct sequences. In both cases we still need the same records of where those sequences occurred.
## References
<a id="ref-kramer-2026"></a>Kramer et al. (2026). [Panmap and placement in a pangenome mutation-annotated network]. *bioRxiv, preprint, version 2*. [Source](https://www.biorxiv.org/content/10.64898/2026.03.29.711974v2)

<a id="ref-raasveldt-2019"></a>Raasveldt and Mühleisen (2019). DuckDB: an embeddable analytical database. *Proceedings of SIGMOD, 1981–1984*. [doi:10.1145/3299869.3320212](https://doi.org/10.1145/3299869.3320212)

<a id="ref-walia-2026"></a>Walia et al. (2026). [PanMAN and the representation of pangenomes by mutation-annotated networks]. *Nature Genetics*. [doi:10.1038/s41588-025-02478-7](https://doi.org/10.1038/s41588-025-02478-7)
