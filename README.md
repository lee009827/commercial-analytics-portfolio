# Project A · Vietnam Retail Market Expansion

This portfolio examines which Vietnamese provincial markets warrant further retail research. It covers 63 historical markets, with a 2019–2024 national series, 2022–2024 screening and commercial spotlights on Ninh Binh and Can Tho.

Project author: Shuze Li

## Read the work

- [Commercial Assessment Report](reports/Commercial_Assessment_Report.pdf) · six pages
- [Behind the Analysis](reports/Behind_the_Analysis.pdf) · research approach and personal contribution
- Dashboard previews · [National market](dashboards/01_national_market_overview.png), [Provincial screening](dashboards/02_provincial_market_screening.png), [Ninh Binh](dashboards/03_ninh_binh_commercial_spotlight.png), [Can Tho](dashboards/04_can_tho_commercial_spotlight.png)
- [Data dictionary](docs/data_dictionary.md), [official sources and page references](docs/official_source_register.csv), and [validation summary](docs/validation_summary.md)
- [Python excerpts](code/python), [SQL excerpts](code/sql), and [four authentic sample observations](data/SAMPLE_master_province_year.csv)
- [Rights and attribution](NOTICE.md)

The commercial report and Behind the Analysis refer readers to each other. Public source and calculation context can be found in the source register and validation summary linked above. The Dashboard 01 preview is the available standalone local export. Its final sign-off could not be confirmed.

## Code and verification materials

The code illustrates cleaning, pre-join checks, the joined table, reconciliation and screening. The four-row authentic extract shows the original joined output. The three synthetic inputs below form a separate demonstration dataset. The complete inputs, intermediate tables and database are held privately. This portfolio cannot run the end-to-end workflow. Additional verification materials may be shared separately with verified recruiting contacts at the owner's discretion, subject to applicable third-party rights.

### Run the sample in SQLite

These synthetic inputs use five historical province names and six years (2019–2024). All values are illustrative. Sample outputs describe these five demo markets only. The reports and dashboards use the original study data.

| CSV input | SQLite table | Data rows |
|---|---|---:|
| [Retail sales](data/retail_sales_sample.csv) | `retail_sales_clean` | 30 |
| [Population](data/population_sample.csv) | `population_clean` | 30 |
| [Supermarket counts](data/supermarket_sample.csv) | `supermarket_clean` | 24 |

Ha Giang is deliberately absent from the supermarket file. The join retains all 30 retail rows, with six SQL NULL supermarket counts for Ha Giang. The key is `(province, year)`. The [data dictionary](docs/data_dictionary.md) defines the units.

From the portfolio root, start `sqlite3 :memory:` (SQLite CLI 3.32+) and paste the following commands.

```sql
CREATE TABLE retail_sales_clean (province TEXT, year INTEGER, retail_sales REAL, PRIMARY KEY (province, year));
CREATE TABLE population_clean (province TEXT, year INTEGER, population_thousand REAL, PRIMARY KEY (province, year));
CREATE TABLE supermarket_clean (province TEXT, year INTEGER, supermarket_count INTEGER, PRIMARY KEY (province, year));
.import --csv --skip 1 data/retail_sales_sample.csv retail_sales_clean
.import --csv --skip 1 data/population_sample.csv population_clean
.import --csv --skip 1 data/supermarket_sample.csv supermarket_clean
.read code/sql/01_master_province_year_table.sql
.read code/sql/02_data_validation.sql
.read code/sql/04_national_market_analysis.sql
.read code/sql/05_screen_province.sql
```

Expect 30 joined rows, five provinces, six years, zero duplicate keys and six missing supermarket counts. The annual market analysis computes year-over-year and 2022–2024 cumulative growth for the five demo markets combined. The screening output includes synthetic 2022–2024 nominal retail growth and 2024 retail sales per capita for Ninh Binh and Can Tho. Retail sales per capita is expressed in million VND per person. The Python cleaning excerpts use the original workbook layouts and full-data validation rules.

## Project and AI contribution

As described in *Behind the Analysis*, the project owner designed the research framework, set validation requirements, reviewed outputs and made the research decisions. AI assisted with technical implementation, including coding, data processing and visualisation. The owner completed the first dashboard independently and wrote some of the basic SQL queries.
