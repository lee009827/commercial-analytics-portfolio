# Project A · Vietnam Retail Market Expansion

### Commercial Opportunity Assessment | 2019–2024

**Project Author:** Shuze Li  
**Study Area:** Vietnam — 63 Historical Provincial Markets  
**Project Type:** Independent Commercial Research  
**Tools:** Python · SQL · SQLite · Tableau · Spreadsheets

---

## 1. Project Overview

How can a company develop an initial understanding of an unfamiliar market before committing resources to detailed commercial research?

This project explores Vietnam's retail market through national market analysis, provincial screening and two focused commercial case studies.

Rather than identifying a single best location for retail expansion, the study aims to help businesses understand market differences and identify areas worth further investigation.

The research covers 63 historical provincial markets using publicly available statistical data from 2019 to 2024, with a particular focus on market development between 2022 and 2024.

---

## 2. Key Findings

| Indicator | Result |
|---|---:|
| National nominal turnover growth | 20.71% |
| Approximate CPI-adjusted growth | 12.82% |
| Provincial markets screened | 63 |
| Markets above the national growth benchmark | 26 |

*Growth figures refer to the period from 2022 to 2024.*

### Ninh Binh — Understanding the Nature of Growth

Ninh Binh recorded cumulative nominal growth of 56.12% in the initial screening.

Further research examined two possible explanations: tourism-related consumption and improving resident purchasing power.

Both received partial support. However, further market research is needed to understand whether the growth reflects seasonal visitor demand, recurring local consumption or a combination of both.

### Can Tho — Reconsidering an Initial Finding

The initial screening indicated growth of only 0.05%.

However, alternative official statistical publications reported growth of 22.40% and 27.97%, challenging the original low-growth classification.

The available evidence is more consistent with market expansion than stagnation, although the exact growth rate and reasons for the discrepancies remain unresolved.

Can Tho should therefore remain under consideration for further commercial investigation.

---

## 3. Research Framework

The project follows a five-stage commercial research framework:

| Stage | Purpose | Status |
|---|---|---|
| 1. Market Overview | Understand the broader market and its development | Completed |
| 2. Market Screening | Compare markets and identify areas of interest | Completed |
| 3. Commercial Spotlight | Investigate selected markets and specific questions | Completed |
| 4. Primary Market Research | Understand customers, competition and local business conditions | Outside project scope |
| 5. Commercial Decision | Evaluate opportunities against company-specific objectives | Outside project scope |

The first three stages are covered by Project A.

The framework can also be applied to other industries and geographical markets by adapting the indicators and research methods to the commercial question.

> The purpose of the screening is not to identify a universally attractive market, but to allow companies to identify markets that suit their own commercial priorities.

---

## 4. Read the Work

### Commercial Assessment Report

[**Read the Commercial Assessment Report (PDF)**](reports/Commercial_Assessment_Report.pdf)

A six-page report presenting the national market overview, provincial screening, two commercial spotlights and their implications for further market research.

### Behind the Analysis

[**Read Behind the Analysis (PDF)**](reports/Behind_the_Analysis.pdf)

A personal account of how I approached the project, structured the research, worked with imperfect information and reconsidered my initial findings.

While the commercial report presents what I found, this article explains how I think and why I made certain research decisions.

---

## 5. Dashboard Previews

### National Market Overview

![National Market Overview](dashboards/01_national_market_overview.png)

An overview of national market development, post-pandemic recovery and the approximate impact of inflation on turnover growth.

### Provincial Market Screening

![Provincial Market Screening](dashboards/02_provincial_market_screening.png)

A comparison of provincial market size and growth across Vietnam's 63 historical provincial markets.

### Ninh Binh Commercial Spotlight

[View Dashboard](dashboards/03_ninh_binh_commercial_spotlight.png)

An investigation into tourism-related consumption and resident purchasing power.

### Can Tho Commercial Spotlight

[View Dashboard](dashboards/04_can_tho_commercial_spotlight.png)

A comparison of official statistical sources and a reconsideration of the initial screening result.

---

## 6. Data Sources and Validation

The research primarily uses official Vietnamese statistical publications covering:

- Retail sales and consumer services turnover
- Population
- Supermarket counts
- Consumer Price Index (CPI)
- Provincial statistical yearbooks
- Local socio-economic and tourism reports

Data validation was conducted throughout the research process, including checks on missing values, duplicate keys, table joins and national reconciliation.

Supporting documents:

- [Data Dictionary](docs/data_dictionary.md)
- [Official Sources and Page References](docs/official_source_register.csv)
- [Data Validation Summary](docs/validation_summary.md)

The study uses historical provincial boundaries prior to the 2025 administrative restructuring.

---

## 7. Code and Sample Data

Selected technical materials are provided to illustrate the data preparation, validation and analytical processes behind the project.

### Python and SQL

- [Python Scripts](code/python)
- [SQL Scripts](code/sql)

The scripts cover data cleaning, pre-join validation, master table construction, data validation, national reconciliation and market screening.

### Sample Data

- [Authentic Sample Observations](data/SAMPLE_master_province_year.csv)

This four-row extract contains authentic observations from the original joined dataset.

A separate synthetic demonstration dataset is also provided for testing selected SQL scripts.

| Demonstration Dataset | SQLite Table | Rows |
|---|---|---:|
| [Retail Sales](data/retail_sales_sample.csv) | `retail_sales_clean` | 30 |
| [Population](data/population_sample.csv) | `population_clean` | 30 |
| [Supermarket Counts](data/supermarket_sample.csv) | `supermarket_clean` | 24 |

The synthetic data covers five historical province names and six years, from 2019 to 2024. All numerical values are illustrative and are not used in the commercial reports or dashboards.

<details>
<summary>Run the demonstration in SQLite</summary>

### Requirements

SQLite CLI 3.32 or later.

From the repository root, start:

```bash
sqlite3 :memory:
```

Then execute:

```sql
CREATE TABLE retail_sales_clean (
    province TEXT,
    year INTEGER,
    retail_sales REAL,
    PRIMARY KEY (province, year)
);

CREATE TABLE population_clean (
    province TEXT,
    year INTEGER,
    population_thousand REAL,
    PRIMARY KEY (province, year)
);

CREATE TABLE supermarket_clean (
    province TEXT,
    year INTEGER,
    supermarket_count INTEGER,
    PRIMARY KEY (province, year)
);

.import --csv --skip 1 data/retail_sales_sample.csv retail_sales_clean
.import --csv --skip 1 data/population_sample.csv population_clean
.import --csv --skip 1 data/supermarket_sample.csv supermarket_clean

.read code/sql/01_master_province_year_table.sql
.read code/sql/02_data_validation.sql
.read code/sql/04_national_market_analysis.sql
.read code/sql/05_screen_province.sql
```

### Expected Validation Results

| Validation Check | Expected Result |
|---|---:|
| Joined rows | 30 |
| Provinces | 5 |
| Years | 6 |
| Duplicate keys | 0 |
| Missing supermarket counts | 6 |

Ha Giang is deliberately absent from the demonstration supermarket dataset.

The LEFT JOIN retains all 30 retail observations, with six NULL supermarket counts. This demonstrates how missing information can be preserved without unnecessarily excluding market observations.

The annual market analysis describes the five synthetic demonstration markets combined, rather than the Vietnamese national market.

Retail turnover per capita is expressed in million VND per person.

The Python cleaning scripts use the original workbook layouts and full-data validation requirements.

</details>

The public repository contains selected technical materials rather than the complete research environment. It supports a limited demonstration but does not reproduce the original study end to end.

---

## 8. Research Limitations

This project provides an initial commercial understanding of the market rather than a final investment or store location recommendation.

Several limitations should be considered:

- Provincial turnover includes both retail goods and consumer services.
- Turnover per resident does not exclusively represent resident consumption.
- National CPI provides only an approximate adjustment for price changes.
- Different official statistical publications may present inconsistent figures.
- Provincial statistics cannot fully describe individual customers, local competition or specific retail catchment areas.
- Primary market research was not conducted as part of this project.

These limitations help define the questions that should be addressed through further commercial investigation.

---

## 9. Personal Contribution and AI Assistance

I designed the research framework, selected the analytical indicators, established validation requirements and made decisions regarding the interpretation and scope of the research.

AI played a significant role in technical implementation, including coding, data processing and visualisation. I independently completed the first dashboard and wrote some of the basic SQL queries.

My focus throughout the project was on understanding the commercial questions, evaluating the available evidence and ensuring that the findings remained within the limits of what the data could support.

Further reflections on my working approach and personal contribution are available in [Behind the Analysis](reports/Behind_the_Analysis.pdf).

---

## 10. Project Ownership and Access

This repository presents selected materials from an independent commercial research project completed in November 2026.

The complete working datasets, editable Tableau workbooks, detailed calculation files and research records are retained privately to protect the integrity and originality of the project.

Additional supporting materials may be made available upon request for legitimate recruitment and professional verification purposes.

No general open-source licence is granted for the original project materials. Third-party data and publications remain subject to their respective ownership and usage terms.

Please refer to [NOTICE.md](NOTICE.md) for further information on rights and attribution.

---

*Understanding before judging.*

Shuze Li · November 2026

As described in *Behind the Analysis*, the project owner designed the research framework, set validation requirements, reviewed outputs and made the research decisions. AI assisted with technical implementation, including coding, data processing and visualisation. The owner completed the first dashboard independently and wrote some of the basic SQL queries.
