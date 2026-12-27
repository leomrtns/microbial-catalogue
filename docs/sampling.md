# Sampling and metadata
A map of sampling sites drawn from public genomes includes only the places a reader can identify from the records. A gap on the map may reflect the distribution of the organism, the intensity of local sampling or the way a study reported its results. Even a census of the archive cannot distinguish these explanations on its own.
## What entered the collection?
Consider a surveillance programme that sequences several isolates from the same patient and an environmental survey that sequences one sample per site. A count of assemblies gives the large surveillance programme substantial weight. A count of people or sites gives each sampling unit equal weight within its own study. Neither count establishes how common an organism is in the wider population.

Some records can be distinguished only by consulting the provenance of the sequence. Two assemblies of one isolate provide information about reconstruction. Two isolates from the same specimen may also tell us something about diversity within the specimen. The same accession can appear in several collections, so a comparison of independent observations begins with the original sample identifiers and the relationships between them.

In AllTheBacteria (ATB), [Hunt et al. (2024, preprint)](#ref-hunt-2024) collected public sequencing data from bacterial isolates. Related isolates from a large investigation can dominate a comparison even after every duplicate assembly has been removed.
## Which observations are eligible?
To compare geographical coverage across years, start with the assemblies assigned to each collection year. Within each year, divide the number with a recorded country by the total number of assemblies from that year. The denominator includes assemblies whose country is unknown. If the question concerns coverage across the entire collection, assemblies without a date belong in the denominator too.

These two omissions can be related. For example, when a study supplies no specimen descriptions, both the date and the country may be missing for every sample it contributes. Estimating joint coverage by multiplying the two proportions would assume that knowing whether one field was recorded tells us nothing about the other. A table of the four combinations lets us examine that assumption directly.

In the [study of ATB metadata](results.md#country-coverage-by-collection-year), the order of two years by assembly count reverses when a recorded country becomes a condition of inclusion. The study retains both denominators and the undated records so that a reader can see how much of the difference arises from the eligibility rule.
## Precision and provenance
A habitat label can refer to the sampled material, the host or the surrounding environment. A river sediment sample belongs to a freshwater study, but a comparison with the water column requires the original material to be known. The same problem arises in host studies when a broad label such as *gut* obscures the part of the digestive tract sampled. For a comparison across studies we would retain the original description alongside the term assigned for the comparison.

A field headed *date* may describe specimen collection, sequencing, deposition or retrieval of the metadata. Only the first gives direct evidence about when the organism was sampled. A year gives less precise evidence than a day, but it may be sufficient to assign an observation to a study period. A reported interval spanning two periods can be left unresolved and counted separately. Substituting the first day of the interval would assign every such record to the earlier period.

A country can likewise describe the place of collection or the institution that submitted the record. A curated assignment and the free text from which it was derived share a source. Retaining both allows us to check the interpretation. A later correction to that assignment changes the description of the sample without adding an observation. The European Nucleotide Archive exports and the curated ATB table preserve different amounts of this history.
## Implications for a study
For a comparison across years we would first report the numbers of eligible assemblies contributed by each study. If a change in coverage is concentrated in a few large studies, restricting the comparison to studies represented in both years could alter the result. That restriction would also exclude genuinely new sampling programmes. An annual total alone cannot distinguish these explanations.

The same issue affects comparisons of gene trees. A restriction on geographical information can remove every representative of a lineage from one family while leaving several in another. Before interpreting a change in support for a particular branch, we would establish which families still contain the taxa needed to distinguish its alternatives.

With genefam-dist we could compare the rankings of the same candidate trees before and after the restriction for each family that remains informative. With guenomu we could examine whether the posterior support for the branch changes when entire families become ineligible. A comparison restricted to families present in both analyses would help separate the loss of families from the loss of taxa within them.
## References
<a id="ref-hunt-2024"></a>Hunt et al. (2024). [AllTheBacteria, bacterial isolate genomes from public sequencing archives]. *bioRxiv, preprint*. [doi:10.1101/2024.03.08.584059](https://doi.org/10.1101/2024.03.08.584059)
