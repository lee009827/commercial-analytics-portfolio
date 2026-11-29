CREATE VIEW national_annual_sales AS
SELECT
    year,
    SUM(retail_sales) AS total_sales
FROM master_province_year
GROUP BY year;

SELECT
    a.year,
    ROUND(a.total_sales, 1) AS total_sales,
    ROUND(
        (a.total_sales / b.total_sales - 1) * 100,
        2
    ) AS yoy_growth_pct

FROM national_annual_sales AS a

LEFT JOIN national_annual_sales AS b
    ON a.year = b.year + 1

ORDER BY a.year;

SELECT
    a.year AS start_year,
    b.year AS end_year,

    ROUND(
        (b.total_sales / a.total_sales - 1) * 100,
        2
    ) AS cumulative_growth_pct

FROM national_annual_sales AS a

JOIN national_annual_sales AS b
    ON b.year = a.year + 2

WHERE a.year = 2022;
