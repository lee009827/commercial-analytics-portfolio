SELECT
    COUNT(*) AS total_rows,
    COUNT(DISTINCT province) AS provinces,
    COUNT(DISTINCT year) AS years,
    COUNT(retail_sales) AS retail_values,
    COUNT(population_thousand) AS population_values,
    COUNT(supermarket_count) AS supermarket_values
FROM master_province_year;



SELECT
    province,
    year,
    COUNT(*) AS records
FROM master_province_year
GROUP BY province, year
HAVING COUNT(*) > 1;



SELECT
    province,
    year
FROM master_province_year
WHERE supermarket_count IS NULL
ORDER BY year;
