SELECT
    year,
    SUM(retail_sales) AS total_retail,
    SUM(population_thousand) AS total_population
FROM master_province_year
GROUP BY year
ORDER BY year;
