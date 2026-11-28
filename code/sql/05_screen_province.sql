CREATE VIEW provincial_screening AS

SELECT
    a.province,

    b.retail_sales AS sales_2024,

    ROUND(
        (b.retail_sales / NULLIF(a.retail_sales, 0) - 1) * 100,
        2
    ) AS growth_pct,

    ROUND(
        b.retail_sales - a.retail_sales,
        2
    ) AS absolute_growth,

    ROUND(
        b.retail_sales / NULLIF(b.population_thousand, 0),
        2
    ) AS sales_per_capita,

    a.supermarket_count AS supermarkets_2022,
    b.supermarket_count AS supermarkets_2024,

    b.supermarket_count - a.supermarket_count
        AS supermarket_change

FROM master_province_year AS a

JOIN master_province_year AS b
    ON a.province = b.province

WHERE a.year = 2022
    AND b.year = 2024;

SELECT
    province,
    sales_2024
FROM provincial_screening
ORDER BY sales_2024 DESC
LIMIT 10;

SELECT
    province,
    growth_pct
FROM provincial_screening
ORDER BY growth_pct DESC
LIMIT 10;

SELECT
    province,
    absolute_growth
FROM provincial_screening
ORDER BY absolute_growth DESC
LIMIT 10;

SELECT
    province,
    sales_per_capita
FROM provincial_screening
ORDER BY sales_per_capita DESC
LIMIT 10;


SELECT
    province,
    supermarkets_2022,
    supermarkets_2024,
    supermarket_change
FROM provincial_screening
WHERE supermarket_change IS NOT NULL
ORDER BY supermarket_change DESC
LIMIT 10;

SELECT
    province,
    sales_2024,
    growth_pct,
    absolute_growth
FROM provincial_screening
WHERE growth_pct > 20.71
ORDER BY growth_pct DESC;

SELECT *
FROM provincial_screening
WHERE province IN ('Ninh Binh', 'Can Tho');

SELECT *
FROM provincial_screening
ORDER BY growth_pct DESC
