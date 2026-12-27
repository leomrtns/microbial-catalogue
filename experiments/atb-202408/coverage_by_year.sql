-- The Forde metadata record missing values as the text NA.
-- Keep the undated records in a separate row so totals include all assemblies.
SELECT coalesce(year, 'NA') AS collection_year,
       count(*) AS assemblies,
       count(*) FILTER (WHERE country IS NOT NULL AND country <> 'NA') AS country_recorded,
       count(*) FILTER (WHERE country IS NULL OR country = 'NA') AS country_missing
FROM records
GROUP BY 1
ORDER BY 1
