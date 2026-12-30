# Bluestock Fintech – Mutual Fund Data Dictionary

## 1. Project Overview

This document explains the datasets used in the Mutual Fund Data Analysis project.

It describes the column names, data types, meanings, and source files.

### Database Name
bluestock_mf.db

### Data Sources
- Original CSV datasets provided for the project.
- Mutual Fund API (MFAPI) for live NAV data.

## 2. Database Tables

The project contains six main database tables:

1. dim_fund – Stores mutual fund details.
2. dim_date – Stores date information.
3. fact_nav – Stores daily Net Asset Value (NAV).
4. fact_transactions – Stores investor transactions.
5. fact_performance – Stores mutual fund performance.
6. fact_aum – Stores Assets Under Management details.

## 3. Table: dim_fund

**Purpose:** Stores basic information about each mutual fund scheme.

| Column Name | Data Type | Description |
|---|---|---|
| amfi_code | INTEGER | Unique AMFI scheme code |
| fund_house | TEXT | Name of the mutual fund company |
| scheme_name | TEXT | Name of the mutual fund scheme |
| category | TEXT | Fund category, such as Equity or Debt |
| sub_category | TEXT | Specific fund category |
| plan | TEXT | Direct or Regular plan |
| launch_date | DATE | Date the fund was launched |
| benchmark | TEXT | Benchmark index used for comparison |
| expense_ratio_pct | REAL | Annual fund expense ratio in percentage |
| exit_load_pct | REAL | Exit load charged on redemption |
| min_sip_amount | REAL | Minimum SIP investment amount |
| min_lumpsum_amount | REAL | Minimum one-time investment amount |
| fund_manager | TEXT | Name of the fund manager |
| risk_category | TEXT | Risk level of the fund |
| sebi_category_code | TEXT | SEBI category code |

## 4. Table: dim_date

**Purpose:** Stores date-related information for analysing data by day, month, quarter, and year.

| Column Name | Data Type | Description |
|---|---|---|
| date_id | INTEGER | Unique date identifier in YYYYMMDD format |
| full_date | DATE | Complete calendar date |
| day | INTEGER | Day of the month |
| month | INTEGER | Month number (1–12) |
| year | INTEGER | Calendar year |
| quarter | INTEGER | Quarter of the year (1–4) |
| month_name | TEXT | Name of the month |
| day_name | TEXT | Name of the weekday |

## 5. Table: fact_nav

**Purpose:** Stores the daily Net Asset Value (NAV) of mutual fund schemes.

| Column Name | Data Type | Description |
|---|---|---|
| nav_id | INTEGER | Unique NAV record identifier |
| amfi_code | INTEGER | AMFI code identifying the mutual fund |
| date_id | INTEGER | Date identifier linked to dim_date |
| nav | REAL | Net Asset Value of the mutual fund |

**Relationships:**
- amfi_code references dim_fund.
- date_id references dim_date.

## 6. Table: fact_transactions

**Purpose:** Stores investor mutual fund transaction details.

| Column Name | Data Type | Description |
|---|---|---|
| transaction_id | INTEGER | Unique transaction identifier |
| investor_id | TEXT | Unique investor identifier |
| date_id | INTEGER | Transaction date identifier |
| amfi_code | INTEGER | AMFI scheme code |
| transaction_type | TEXT | SIP, Lumpsum, or Redemption |
| amount_inr | REAL | Transaction amount in Indian Rupees |
| state | TEXT | Investor's state |
| city | TEXT | Investor's city |
| city_tier | TEXT | City classification |
| age_group | TEXT | Investor age group |
| gender | TEXT | Investor gender |
| annual_income_lakh | REAL | Investor's annual income in lakhs |
| payment_mode | TEXT | Transaction payment method |
| kyc_status | TEXT | Investor KYC verification status |

**Relationships:**
- date_id references dim_date.
- amfi_code references dim_fund.

## 7. Table: fact_performance

**Purpose:** Stores mutual fund performance and risk-related information.

| Column Name | Data Type | Description |
|---|---|---|
| performance_id | INTEGER | Unique performance record ID |
| amfi_code | INTEGER | AMFI scheme code |
| return_1yr_pct | REAL | One-year fund return percentage |
| return_3yr_pct | REAL | Three-year fund return percentage |
| return_5yr_pct | REAL | Five-year fund return percentage |
| benchmark_3yr_pct | REAL | Three-year benchmark return |
| alpha | REAL | Fund's excess return measure |
| beta | REAL | Fund's market risk measure |
| sharpe_ratio | REAL | Risk-adjusted return measure |
| sortino_ratio | REAL | Downside risk-adjusted return |
| std_dev_ann_pct | REAL | Annualised standard deviation |
| max_drawdown_pct | REAL | Maximum percentage decline |
| aum_crore | REAL | Assets under management in crores |
| expense_ratio_pct | REAL | Annual expense ratio percentage |
| morningstar_rating | REAL | Morningstar fund rating |
| risk_grade | TEXT | Fund risk grade |

**Relationship:**
- amfi_code references dim_fund.

## 8. Table: fact_aum

**Purpose:** Stores Assets Under Management (AUM) information for each mutual fund house over time.

| Column Name | Data Type | Description |
|---|---|---|
| aum_id | INTEGER | Unique AUM record identifier |
| date_id | INTEGER | Date identifier linked to dim_date |
| fund_house | TEXT | Name of the mutual fund company |
| aum_lakh_crore | REAL | AUM measured in lakh crore |
| aum_crore | REAL | AUM measured in crore |
| num_schemes | INTEGER | Number of schemes managed by the fund house |

**Relationship:**
- date_id references dim_date.

## 9. Supporting Tables

### 9.1 portfolio_holdings

**Purpose:** Stores individual securities held in mutual fund portfolios.

| Column Name | Data Type | Description |
|---|---|---|
| amfi_code | INTEGER | Mutual fund scheme code |
| portfolio_date | DATE | Portfolio reporting date |
| stock_name | TEXT | Name of the security |
| sector | TEXT | Industry sector |
| quantity | REAL | Number of units held |
| market_value_cr | REAL | Market value in crores |
| weight_pct | REAL | Percentage weight in portfolio |
| current_price_inr | REAL | Current security price in rupees |

### 9.2 benchmark_indices

**Purpose:** Stores historical benchmark index values.

| Column Name | Data Type | Description |
|---|---|---|
| date | DATE | Index date |
| index_name | TEXT | Name of the benchmark index |
| close_value | REAL | Closing index value |

### 9.3 monthly_sip_inflows

**Purpose:** Stores monthly Systematic Investment Plan (SIP) information.

| Column Name | Data Type | Description |
|---|---|---|
| month | DATE | Reporting month |
| sip_inflow_crore | REAL | Total monthly SIP inflow |
| active_sip_accounts_crore | REAL | Active SIP accounts |
| new_sip_accounts_lakh | REAL | New SIP accounts |
| sip_aum_lakh_crore | REAL | SIP assets under management |
| yoy_growth_pct | REAL | Year-over-year growth percentage |

### 9.4 category_inflows

**Purpose:** Stores monthly net investment inflows by mutual fund category.

| Column Name | Data Type | Description |
|---|---|---|
| month | DATE | Reporting month |
| category | TEXT | Mutual fund category |
| net_inflow_crore | REAL | Net investment inflow in crores |

### 9.5 industry_folio_count

**Purpose:** Stores monthly mutual fund industry folio information.

| Column Name | Data Type | Description |
|---|---|---|
| month | DATE | Reporting month |
| equity_folios_lakh | REAL | Equity folios in lakhs |
| debt_folios_lakh | REAL | Debt folios in lakhs |
| hybrid_folios_lakh | REAL | Hybrid folios in lakhs |
| solution_folios_lakh | REAL | Solution-oriented folios in lakhs |
| total_folios_lakh | REAL | Total industry folios in lakhs |

## 10. Source References

| Dataset | Source File |
|---|---|
| Fund Master | fund_master_cleaned.csv |
| NAV History | nav_history_cleaned.csv |
| Investor Transactions | investor_transactions_cleaned.csv |
| Scheme Performance | scheme_performance_cleaned.csv |
| AUM by Fund House | aum_by_fund_house_cleaned.csv |
| Portfolio Holdings | portfolio_holdings_cleaned.csv |
| Benchmark Indices | benchmark_indices_cleaned.csv |
| Monthly SIP Inflows | monthly_sip_inflows_cleaned.csv |
| Category Inflows | category_inflows_cleaned.csv |
| Industry Folio Count | industry_folio_count_cleaned.csv |

### External API

MFAPI:
https://api.mfapi.in/

### Project Conclusion

The data dictionary documents the six main database tables and five supporting datasets used in the Bluestock Fintech Mutual Fund Data Analysis project.

It provides column names, data types, business definitions, and source references.