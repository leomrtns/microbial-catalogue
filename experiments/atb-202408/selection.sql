
    SELECT record_id, source_batch, country, year FROM records
    WHERE year = '2020' AND country IS NOT NULL AND country <> 'NA'
