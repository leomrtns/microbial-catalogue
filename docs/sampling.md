# Sampling and metadata
On a map of the sampling sites for a species, how should we interpret a blank area? The species may be absent. It is also possible that hardly anyone sampled the area or that the researchers omitted the location from the records they submitted. Even if we examined every publicly available genome of the species, we could not distinguish these explanations from the map alone.

The descriptions that accompany a genome, its *metadata*, may give the date and location of sampling. They may also tell us why investigators chose that specimen. Those details matter even in a comparison of gene histories. If a study requires a known sampling location, whole lineages could be lost from the comparison because their representatives lack that information.

To interpret the map we have to distinguish two decisions. Which specimens did the investigators collect, and which of their records did we accept for the map?
## What entered the collection?
Consider a surveillance programme in which researchers sequence several isolates from each patient. In an environmental survey they might sequence just one sample per site. If we pool the genome assemblies from both studies, we may count the same patient many times. If we count patients in one study and sites in the other, we give each patient or site equal weight within that study. In neither case can we infer how common the organism is in the wider population.

Even within a study, two assemblies may refer to the same isolate or to different isolates from the same specimen. In the first case we can compare how the genome was reconstructed. In the second we may also learn about genetic diversity within the specimen.

An accession is the identifier assigned to a record in an archive. We may encounter the same accession in more than one collection. To establish which observations are independent we need to trace the assemblies back to the original sample identifiers and find out how the samples were obtained.

For AllTheBacteria (ATB), [Hunt et al. (2024, preprint)](#ref-hunt-2024) collected public sequencing data from bacterial isolates. Even if we removed every duplicate assembly, we could still have a large proportion of closely related isolates from a single investigation.
## Which observations are eligible?
What proportion of assemblies have a recorded country of collection? For a particular year, we first identify all the assemblies from specimens collected that year. We divide the number with a recorded country by the total for the year, including those for which the country is unknown. We cannot assign undated specimens to a year. But if we want to know the proportion with a recorded country across the whole collection, we must include their assemblies too.

Suppose the investigators in a study supplied no specimen descriptions. We might lack both a date and a country for every specimen in that study. Could we estimate the proportion of assemblies with both fields by multiplying the proportion with a date by the proportion with a country? We would be assuming that the two omissions were independent. We can examine that assumption by counting the assemblies with both fields, only a date, only a country or neither field.

Consider two years in which investigators collected different numbers of specimens. Even if more assemblies came from the second year, fewer might qualify for a map if a large proportion lacked a country of collection. We can see whether the order changes by comparing the counts for each year before and after requiring a country. We would report undated specimens separately.
## Precision and provenance
When a researcher describes the habitat of a microorganism, the description may refer to the material sampled, its host or the surrounding environment. For example, a researcher might describe both river sediment and water from the same river as *freshwater*. To compare sediment with the water column we need to know which material was sampled. Similarly, if a researcher recorded only *gut*, we cannot identify the part of the digestive tract sampled. To recover these distinctions when comparing studies, we need the original description alongside the term used to group the samples.

A date in a public record might refer to the collection of the specimen, to sequencing or to the submission of the sequence. It might even be the date on which someone retrieved the metadata. For a comparison of when the organisms were sampled, we need the collection date.

For some comparisons we can assign a specimen to a study period even if we know only the year of collection. If the collector reported an interval that spans two periods, we could count the specimen separately and leave the period unresolved. Taking the first day of the interval as the collection date would systematically favour the earlier period.

The country in a record might be the country where the specimen was collected or the one where the submitting institution is based. When a curator infers the country from a written description, we can check the interpretation if we have both the original wording and the assigned country. These are two accounts of the same observation. If the curator later corrects the country, we still have just one sample. How much of this history we can reconstruct differs between the exports from the European Nucleotide Archive and the curated ATB table.
## Implications for a study
To understand why the proportion of assemblies with a recorded country changed between two years, we could start by counting how many assemblies met our criteria in each study in each year. A few large studies may account for most of the change. We could repeat the comparison using only studies that contributed assemblies in both years, bearing in mind that we would then exclude new sampling programmes. From annual totals alone we could not tell whether the same investigators changed their reporting practices or different studies contributed the records.

A similar problem arises when we compare evolutionary trees for different gene families. If we require a country of collection, we may lose every representative of a lineage in one family and still have several in another. Before interpreting a change in support for a branch, we would ask which families still include the species whose relationships are in question.

For each family in which we can still distinguish the alternatives, we could use genefam-dist to compare its gene tree with a common set of candidate species trees. We could then ask how the ranking of those candidates by distance from the gene tree changes when we exclude records without a country.

Some families might drop out of the comparison altogether. Using guenomu, we could estimate the probability of the branch given the gene trees. We would compare this *posterior probability* before and after excluding those families. If we also repeated the comparison using only the families represented in both analyses, we could distinguish the effect of losing entire families from that of losing some species within a family.
## References
<a id="ref-hunt-2024"></a>Hunt et al. (2024). [AllTheBacteria, bacterial isolate genomes from public sequencing archives]. *bioRxiv, preprint*. [doi:10.1101/2024.03.08.584059](https://doi.org/10.1101/2024.03.08.584059)
