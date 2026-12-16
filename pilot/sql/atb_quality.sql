-- The high-quality file must have exactly the rows marked T in the full file.
-- Compare all six fields. A missing counterpart is a separate discrepancy.
SELECT count(*) AS assemblies,
       countif(r.hq = 'T') AS flagged,
       countif(r.hq = 'F') AS excluded,
       count(h.genome) AS in_subset,
       countif(r.hq = 'T' AND h.genome IS NULL) AS missing_from_subset,
       countif(h.genome IS NOT NULL AND r.hq IS DISTINCT FROM 'T') AS unexpected_in_subset,
       countif(h.genome IS NOT NULL AND
               (r.species, r.year, r.country, r.mlst, r.hq) IS DISTINCT FROM
               (h.species, h.year, h.country, h.mlst, h.hq)) AS differing_rows
FROM records r LEFT JOIN atb_hq h ON r.record_id = h.genome
