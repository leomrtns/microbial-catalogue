-- Keep the full classification, including GTDB's species suffixes.
-- One representative can stand for many accessions and NCBI taxon identifiers.
WITH species AS (
    SELECT split_part(lineage, ';', 1) AS domain, lineage,
           count(*) AS members, countif(representative = 't') AS representatives,
           count(DISTINCT ncbi_taxid) AS taxids
    FROM gtdb_r232 GROUP BY domain, lineage
)
SELECT coalesce(domain, 'Total') AS domain, sum(members) AS accessions,
       count(*) AS lineages, countif(members = 1) AS singletons,
       countif(representatives <> 1) AS unexpected_representative_count,
       countif(taxids > 1) AS multiple_taxid_lineages,
       sum(members) FILTER (WHERE taxids > 1) AS accessions_in_multiple_taxid_lineages
FROM species GROUP BY GROUPING SETS ((domain), ()) ORDER BY grouping(domain), domain
