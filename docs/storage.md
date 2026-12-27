# Storing and retrieving sequences
Retrieving a genome and retrieving a gene family place different demands on a collection. An entire genome may be read in one operation. The same number of bases distributed among many isolates may require the disk to seek a new position for almost every record. On a laptop attached to an external hard disk those seeks can account for much of the time spent waiting for the data.
## Storage and access
Many questions about the distribution of families concern identifiers and counts. For these, a local table of occurrences could spare us repeated reads of the sequence archives. The same rows could support a presence matrix, a matrix of copy numbers or an inventory of the loci corresponding to the tips of a gene tree. The pilot’s Parquet tables illustrate how to keep relationships separate from the material they describe.

The cost of retrieving the sequences depends on how they are distributed across files. Coordinates would let us recover a coding sequence from an assembly if we retain the original coordinate convention, strand and annotation version. An index over distinct coding or protein sequences would occupy additional space but could reduce the number of archives read for a single family. Even with such an index we would still need the correspondence between every sequence and its occurrences.

The practical choice depends on measurements on the intended hardware. For a complete collection we also have to allow for the files needed during conversion, when both representations may be on disk.
## Tables, matrices and indexes
In a table of occurrences we would give each annotated locus a row. Its identifier would include the assembly and annotation edition. A separate table could relate that occurrence to each proposed classification. Changing a family boundary would then change the membership records while leaving the evidence for the original locus intact.

To obtain a matrix of copy numbers we would count the distinct loci assigned to each family in each assembly under one classification. If we counted rows after combining alternative classifications, the same locus could contribute twice. A matrix of presence follows by distinguishing positive counts from zero. In both matrices an unresolved assessment needs its own representation. Otherwise, an assembly for which the annotation failed would appear to lack every family.

A columnar format such as Parquet allows a reader to retrieve the identifiers and counts without reading the sequence text. With an analytical database such as DuckDB ([Raasveldt and Mühleisen, 2019](#ref-raasveldt-2019)) we can select the columns required for a study. The proposed index of distinct sequences would serve a separate purpose. For each exact sequence it would identify where the bytes could be read, leaving the correspondence between that sequence and its occurrences in the catalogue.
## Compression and access
For release 0.2 of AllTheBacteria (ATB), the organisers used species assignments to help MiniPhy group similar assemblies. Grouping genomes with much sequence in common gives the compressor more opportunities to reuse sequence. The order of the genomes in an archive need only serve that purpose. Interpreting it as a phylogeny would require independent evidence.

A pangenome mutation-annotated network (PanMAN) instead stores reconstructed sequences and changes along branches. If a change is shared by many descendants, it can be recorded once on their ancestral branch. Recovering a particular occurrence then depends on the correspondence between its original position and the representation in the archive.
## Where PanMAN fits
[Walia et al. (2026)](#ref-walia-2026) compared six collections, each confined to a species. Their largest demonstration concerned closely related viral genomes. [Kramer et al. (2026, preprint)](#ref-kramer-2026) also used a vertebrate mitochondrial pangenome containing 15,655 sequences from 7,893 species. This is evidence of use across species for a shared genomic compartment. The cost of representing whole bacterial genomes across comparable taxonomic breadth remains an open question.

A PanMAN can serve as an optional archive for part of the collection. The catalogue can refer to several such files alongside the original ATB archives. A family found in one well-sampled species and several uncommon genera should remain discoverable across all of them. Tying membership to the availability of a suitable PanMAN would preferentially exclude the organisms that make this comparison interesting.

A family distributed among many genera could occupy hundreds of separate archives. Panmap uses an index of short sequences to place sequencing reads in a PanMAN. It provides little guidance on how quickly a local catalogue could retrieve all occurrences of a family by identifier.
### Copies, paralogues and identity
Consider two genomes with three copies of a family. One has two copies of sequence X and one of Y. The other has one copy of X and two of Y. Their family presence, total copy number and sets of distinct sequences agree. The multiplicity of each sequence differs. To recognise identical profiles across the chosen families, we therefore compare the **multiset of sequences within each family**. A profile is unresolved where the available evidence cannot distinguish a missing copy from incomplete annotation.

PanMAN can represent duplicated sequence blocks. A block can cross a gene boundary and two copies can share a consensus. A UniRef50 assignment describes a cluster at another level again. Orthology concerns the evolutionary history of the copies. Retaining the original loci lets us revisit the interpretation of a duplication without changing which copies were observed.

For fragmented assemblies, preserve the original contig boundaries. Adjacency across a gap can depend on how a reference guided the ordering of contigs. An inferred ancestor also has a different evidential status from an isolate with a collection date. A future link from an assembly to a PanMAN would need an explicit correspondence to a sampled tip and a way to relate positions back to the original contigs.

For guenomu and genefam-dist, the relevant uncertainty concerns the relationships among individual copies. Reusing the tree that encodes a pangenome as the tree for every family would count the same phylogenetic inference repeatedly. Study extracts should preserve the correspondence between tree tips and occurrences even when several tips share a sequence identifier.
### What would justify another copy on disk?
In the [AllTheBacteria storage example](genomes.md#storage-and-access), grouped assemblies account for only about 6.4% of the combined size of the assemblies and Bakta JSON in release 0.2, using decimal units. The next batch adds still more annotations. Halving the size of the assemblies again would have little effect on the cost of storing the collection. Any PanMAN kept alongside the originals initially increases the space used.

For a future storage comparison, the useful measurements are the total bytes retained for the same records and the time to satisfy the same requests on the laptop. Report the first read separately from a repeat served from memory. Compare requests concentrated in one file with equally large requests scattered over many files. Include the cost of creating the archive and its peak memory use. A saving in space has limited value if the original assembly coordinates or duplicate occurrences cannot be recovered reliably.

Evolutionary compression of individual families remains a hypothesis. A short gene leaves little sequence to compress once identical strings share an identifier. Tree topology, labels and changes along branches all take space. Long families with many copies across diverse genomes would be a more informative comparison, although extensive divergence can also increase the number of changes to store. The appropriate baseline is the compressed set of distinct sequences with the same occurrence records in both representations.
## References
<a id="ref-kramer-2026"></a>Kramer et al. (2026). [Panmap and placement in a pangenome mutation-annotated network]. *bioRxiv, preprint, version 2*. [Source](https://www.biorxiv.org/content/10.64898/2026.03.29.711974v2)

<a id="ref-raasveldt-2019"></a>Raasveldt and Mühleisen (2019). DuckDB: an embeddable analytical database. *Proceedings of SIGMOD, 1981–1984*. [doi:10.1145/3299869.3320212](https://doi.org/10.1145/3299869.3320212)

<a id="ref-walia-2026"></a>Walia et al. (2026). [PanMAN and the representation of pangenomes by mutation-annotated networks]. *Nature Genetics*. [doi:10.1038/s41588-025-02478-7](https://doi.org/10.1038/s41588-025-02478-7)
