# Bluestock Mutual Fund Analytics – Data Dictionary

## 1. Project Overview

This data dictionary documents the 10 datasets used in the Bluestock Mutual Fund Analytics Capstone Project.

It describes column names, data types, business definitions and source files to support data cleaning, database development and analytical reporting.

**Project:** Bluestock Mutual Fund Analytics  
**Database:** SQLite  
**Database File:** `bluestock_mf.db`  
**Data Processing:** Python, Pandas and SQLAlchemy  
**Query Language:** SQL

## 2. Fund Master

**Source:** `01_fund_master.csv`  
**Processed File:** `fund_master.csv`  
**Records:** 40

| Column | Data Type | Business Definition |
|---|---|---|
| amfi_code | Integer | Unique AMFI scheme identification code |
| fund_house | String | Mutual fund company name |
| scheme_name | String | Name of the mutual fund scheme |
| category | String | Main fund category |
| sub_category | String | Specific fund classification |
| plan | String | Investment plan type |
| launch_date | Date | Scheme launch date |
| benchmark | String | Benchmark index used for comparison |
| expense_ratio_pct | Float | Annual fund management expense percentage |
| exit_load_pct | Float | Applicable exit load percentage |
| min_sip_amount | Float | Minimum SIP investment amount |
| min_lumpsum_amount | Float | Minimum lump-sum investment amount |
| fund_manager | String | Name of the fund manager |
| risk_category | String | Risk classification of the scheme |
| sebi_category_code | String | SEBI scheme category code |

## 3. NAV History

**Source:** `02_nav_history.csv`  
**Processed File:** `nav_history.csv`  
**Records:** 46,000

| Column | Data Type | Business Definition |
|---|---|---|
| amfi_code | Integer | Unique mutual fund scheme code |
| date | Date | Date of NAV observation |
| nav | Float | Net Asset Value per unit |

## 4. AUM by Fund House

**Source:** `03_aum_by_fund_house.csv`  
**Processed File:** `aum_by_fund_house.csv`  
**Records:** 90

| Column | Data Type | Business Definition |
|---|---|---|
| date | Date | Reporting date |
| fund_house | String | Mutual fund company name |
| aum_lakh_crore | Float | Assets under management in lakh crore |
| aum_crore | Float | Assets under management in crore |
| num_schemes | Integer | Number of schemes managed by the fund house |

## 5. Monthly SIP Inflows

**Source:** `04_monthly_sip_inflows.csv`  
**Processed File:** `monthly_sip_inflows.csv`  
**Records:** 48

| Column | Data Type | Business Definition |
|---|---|---|
| month | Date | Reporting month |
| sip_inflow_crore | Float | Total monthly SIP investment inflow in crore |
| active_sip_accounts_crore | Float | Number of active SIP accounts in crore |
| new_sip_accounts_lakh | Float | Number of newly registered SIP accounts in lakh |
| sip_aum_lakh_crore | Float | SIP assets under management in lakh crore |
| yoy_growth_pct | Float | Year-over-year SIP growth percentage |

**Note:** The first 12 months have missing YoY growth values because previous-year comparison data is unavailable.

## 6. Category Inflows

**Source:** `05_category_inflows.csv`  
**Processed File:** `category_inflows.csv`  
**Records:** 144

| Column | Data Type | Business Definition |
|---|---|---|
| month | Date | Reporting month |
| category | String | Mutual fund investment category |
| net_inflow_crore | Float | Net investment inflow for the category in crore |

## 7. Industry Folio Count

**Source:** `06_industry_folio_count.csv`  
**Processed File:** `industry_folio_count.csv`  
**Records:** 21

| Column | Data Type | Business Definition |
|---|---|---|
| month | Date | Reporting month |
| total_folios_crore | Float | Total mutual fund folios in crore |
| equity_folios_crore | Float | Equity fund folios in crore |
| debt_folios_crore | Float | Debt fund folios in crore |
| hybrid_folios_crore | Float | Hybrid fund folios in crore |
| others_folios_crore | Float | Folios belonging to other categories |

## 8. Scheme Performance

**Source:** `07_scheme_performance.csv`  
**Processed File:** `scheme_performance.csv`  
**Records:** 40

| Column | Data Type | Business Definition |
|---|---|---|
| amfi_code | Integer | Unique scheme identification code |
| scheme_name | String | Mutual fund scheme name |
| fund_house | String | Mutual fund company |
| category | String | Fund category |
| plan | String | Investment plan |
| return_1yr_pct | Float | One-year investment return percentage |
| return_3yr_pct | Float | Three-year investment return percentage |
| return_5yr_pct | Float | Five-year investment return percentage |
| benchmark_3yr_pct | Float | Three-year benchmark return percentage |
| alpha | Float | Measure of return relative to expected benchmark performance |
| beta | Float | Measure of sensitivity to market movements |
| sharpe_ratio | Float | Risk-adjusted return measure |
| sortino_ratio | Float | Risk-adjusted return measure focused on downside risk |
| std_dev_ann_pct | Float | Annualized standard deviation of returns |
| max_drawdown_pct | Float | Maximum observed percentage decline from a peak |
| aum_crore | Float | Assets under management in crore |
| expense_ratio_pct | Float | Annual expense ratio percentage |
| morningstar_rating | Float | Morningstar scheme rating |
| risk_grade | String | Risk classification grade |

## 9. Investor Transactions

**Source:** `08_investor_transactions.csv`  
**Processed File:** `investor_transactions.csv`  
**Records:** 32,778

| Column | Data Type | Business Definition |
|---|---|---|
| investor_id | String | Unique investor identification |
| transaction_date | Date | Date of transaction |
| amfi_code | Integer | Mutual fund scheme code |
| transaction_type | String | SIP, Lumpsum or Redemption |
| amount_inr | Float | Transaction amount in Indian rupees |
| state | String | Investor's state |
| city | String | Investor's city |
| city_tier | String | City classification by tier |
| age_group | String | Investor age category |
| gender | String | Investor gender field as recorded in the dataset |
| annual_income_lakh | Float | Annual income in lakh |
| payment_mode | String | Mode used for payment |
| kyc_status | String | Customer KYC verification status |

## 10. Portfolio Holdings

**Source:** `09_portfolio_holdings.csv`  
**Processed File:** `portfolio_holdings.csv`  
**Records:** 322

| Column | Data Type | Business Definition |
|---|---|---|
| amfi_code | Integer | Mutual fund scheme identification code |
| stock_symbol | String | Stock exchange symbol |
| stock_name | String | Company or stock name |
| sector | String | Industry sector |
| weight_pct | Float | Stock weight in the fund portfolio percentage |
| market_value_cr | Float | Market value of holding in crore |
| current_price_inr | Float | Current stock price in rupees |
| portfolio_date | Date | Portfolio reporting date |

## 11. Benchmark Indices

**Source:** `10_benchmark_indices.csv`  
**Processed File:** `benchmark_indices.csv`  
**Records:** 8,050

| Column | Data Type | Business Definition |
|---|---|---|
| date | Date | Benchmark observation date |
| index_name | String | Name of the benchmark index |
| close_value | Float | Closing value of the benchmark index |

## 12. Database Schema

The SQLite database contains the following 11 project tables:

| Table Name | Description |
|---|---|
| dim_fund | Mutual fund master information |
| dim_date | Date dimension |
| fact_nav | Historical NAV records |
| fact_transactions | Investor transaction records |
| fact_performance | Mutual fund performance metrics |
| fact_aum | Assets under management |
| monthly_sip_inflows | Monthly SIP statistics |
| category_inflows | Category-wise investment inflows |
| industry_folio_count | Industry folio statistics |
| portfolio_holdings | Mutual fund portfolio holdings |
| benchmark_indices | Benchmark index values |

## 13. Data Sources and References

The project uses the following source files:

- `data/raw/01_fund_master.csv`
- `data/raw/02_nav_history.csv`
- `data/raw/03_aum_by_fund_house.csv`
- `data/raw/04_monthly_sip_inflows.csv`
- `data/raw/05_category_inflows.csv`
- `data/raw/06_industry_folio_count.csv`
- `data/raw/07_scheme_performance.csv`
- `data/raw/08_investor_transactions.csv`
- `data/raw/09_portfolio_holdings.csv`
- `data/raw/10_benchmark_indices.csv`

The cleaned versions are stored in `data/processed/`.

## 14. Conclusion

This data dictionary provides a structured reference for the Bluestock Mutual Fund Analytics project. It supports better understanding of the datasets, database relationships, data processing activities and analytical SQL queries.