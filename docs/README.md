# Microbial Catalogue

The metadata pilot keeps a history of your records. When a new release changes a value, you can see what changed and still read the original observation.

[Run the pilot](quickstart.md) · [Download public metadata](download.md) · [Read the results](results.md)

<div class="scale">
  <strong>2,440,377 records in the simulated second release</strong>
  <div class="bar" aria-hidden="true"><span></span><span></span></div>
  <div class="labels"><span>1,932,812 retained</span><span>507,565 added</span></div>
</div>

The simulation uses the published sizes of AllTheBacteria release 0.2 and the August 2024 increment. The individual records are invented. A separate check uses published aggregate counts and an archive inventory.

## What a snapshot keeps

Suppose the collection date in a record changes from `2021` to `2021-04`. The two snapshots retain both values. The comparison counts a revision. If the date was originally empty, it counts a newly filled field instead.

Each snapshot is a Parquet file and a small JSON manifest. The manifest records the source name, import time, checksums, row count and missing values. The [snapshot guide](snapshots.md) explains how to compare versions and inspect an individual row.

## Current scope

This first version covers administrative metadata and provenance. It does not read Bakta JSON or FASTA archives, identify duplicate genomes, or generate a gene-family catalogue. The [data sources](sources.md) distinguish the public evidence from the synthetic test cases.
