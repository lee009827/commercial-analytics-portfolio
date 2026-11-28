# Validation summary

A local replay ran the four Python scripts against copies of the archived workbooks. All three cleaned datasets matched the archived CSV records. The six SQL scripts then ran in a fresh SQLite database using explicit types and SQL NULL for blanks. The rebuilt master, national annual view, screening view and CPI index matched the saved database. The screening and CPI exports matched the saved CSVs. SQLite integrity check passed.

The master has 378 distinct province-year keys across 63 markets and six years. Six Ha Giang supermarket values remain missing. The national comparison reconciles the E08.02 whole-country row against the summed provincial series. The 2022 difference is 0.1 billion VND at the published precision. Screening uses the 2022–2024 provincial totals. The spotlights retain official statistical series as separate vintages.

The Can Tho evidence set includes the 2023 and 2024 statistical yearbooks plus the 2024 year-end report. The withdrawn 2022 and 2023 year-end reports are excluded. The [source register](official_source_register.csv) gives the relevant publication locators.
