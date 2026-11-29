CREATE TABLE master_province_year AS

SELECT
    r.province,
    r.year,
    r.retail_sales,
    p.population_thousand,
    s.supermarket_count

FROM retail_sales_clean AS r

LEFT JOIN population_clean AS p
    ON r.province = p.province
    AND r.year = p.year

LEFT JOIN supermarket_clean AS s
    ON r.province = s.province
    AND r.year = s.year;

SELECT
    COUNT(*) AS total_rows,
    COUNT(DISTINCT province) AS provinces,
    COUNT(DISTINCT year) AS years
FROM master_province_year;
