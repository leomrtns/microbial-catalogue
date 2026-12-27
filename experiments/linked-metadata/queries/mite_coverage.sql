-- Retain unlinked and retired entries. Count each kind of observation once.
-- Recompute totals because MIBiG IDs and references can span both groups.
SELECT coalesce(status, 'Total') AS status, count(DISTINCT e.mite_id) AS entries,
       count(DISTINCT l.mite_id) AS linked_entries,
       count(DISTINCT l.mibig_id) AS mibig_entries,
       count(DISTINCT (l.mibig_id, l.mite_id)) FILTER (WHERE l.mibig_id IS NOT NULL) AS pairs,
       count(c.reference_id) AS citations,
       count(DISTINCT c.reference_raw) AS verbatim_strings,
       count(DISTINCT c.reference_id) AS trimmed_strings,
       count(DISTINCT lower(c.reference_id)) AS case_folded_strings
FROM mite_entries e
LEFT JOIN mibig_links l ON e.mite_id = l.mite_id
LEFT JOIN link_references c ON l.mite_id = c.mite_id AND l.mibig_id = c.mibig_id
GROUP BY GROUPING SETS ((status), ()) ORDER BY grouping(status), status
