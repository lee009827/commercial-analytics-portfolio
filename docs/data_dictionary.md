# Data dictionary

The joined panel covers 63 historical Vietnamese markets from 2019 to 2024. Each row represents a province and calendar year. The composite key is `province, year`.

| Field | Type | Definition |
|---|---|---|
| province | TEXT | Standardised name for a pre-2025 provincial market |
| year | INTEGER | Observation year |
| retail_sales | REAL | Nominal retail sales of goods and services, billion VND, NSO E08.02 |
| population_thousand | REAL | Annual average population, thousand people, NSO E02.01 |
| supermarket_count | INTEGER or NULL | Supermarkets at 31 December, NSO E08.05. Empty sample fields represent NULL. |

The raw workbook exports are wide tables. Cleaning standardises names, reshapes historical values, drops aggregate and legacy placeholder rows from the panel, and retains missing supermarket observations. The screening window is 2022–2024. Growth is endpoint change divided by the starting value. National price adjustment uses the chained annual average CPI series (2019 = 100).
