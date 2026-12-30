

\# Mutual Fund Analytics - Data Dictionary



\## Project Overview



This document describes the datasets used in the Mutual Fund Analytics project, including their columns, data types, definitions, and source files.



\*\*Database:\*\* SQLite  

\*\*Database File:\*\* bluestock\_mf.db  

\*\*Data Source:\*\* Bluestock-provided datasets  

\*\*Total Datasets:\*\* 10



\---



\## 1. Fund Master



\*\*Source:\*\* `01\_fund\_master.csv`  

\*\*Cleaned File:\*\* `data/processed/01\_fund\_master.csv`  

\*\*Database Table:\*\* `dim\_fund`



| Column | Data Type | Description |

|---|---|---|

| amfi\_code | INTEGER | Unique AMFI scheme identifier |

| fund\_house | TEXT | Mutual fund company name |

| scheme\_name | TEXT | Name of the mutual fund scheme |

| category | TEXT | Broad fund category |

| sub\_category | TEXT | Specific fund subcategory |

| plan | TEXT | Direct or regular plan |

| launch\_date | DATE | Scheme launch date |

| benchmark | TEXT | Benchmark index of the scheme |

| expense\_ratio\_pct | REAL | Annual expense ratio percentage |

| exit\_load\_pct | REAL | Exit load percentage |

| min\_sip\_amount | REAL | Minimum SIP investment amount |

| min\_lumpsum\_amount | REAL | Minimum lump sum investment |

| fund\_manager | TEXT | Name of fund manager |

| risk\_category | TEXT | Risk classification |

| sebi\_category\_code | TEXT | SEBI category identifier |



\---



\## 2. NAV History



\*\*Source:\*\* `02\_nav\_history.csv`  

\*\*Cleaned File:\*\* `data/processed/02\_nav\_history.csv`  

\*\*Database Table:\*\* `fact\_nav`



| Column | Data Type | Description |

|---|---|---|

| amfi\_code | INTEGER | AMFI scheme identifier |

| date | DATE | NAV record date |

| nav | REAL | Net Asset Value of the scheme |



\---



\## 3. AUM by Fund House



\*\*Source:\*\* `03\_aum\_by\_fund\_house.csv`  

\*\*Cleaned File:\*\* `data/processed/03\_aum\_by\_fund\_house.csv`  

\*\*Database Table:\*\* `fact\_aum`



| Column | Data Type | Description |

|---|---|---|

| date | DATE | Reporting date |

| fund\_house | TEXT | Mutual fund company |

| aum\_lakh\_crore | REAL | Assets under management in lakh crore |

| aum\_crore | REAL | Assets under management in crore |

| num\_schemes | INTEGER | Number of schemes managed |



\---



\## 4. Monthly SIP Inflows



\*\*Source:\*\* `04\_monthly\_sip\_inflows.csv`  

\*\*Cleaned File:\*\* `data/processed/04\_monthly\_sip\_inflows.csv`  

\*\*Database Table:\*\* `monthly\_sip\_inflows`



| Column | Data Type | Description |

|---|---|---|

| month | DATE | Reporting month |

| sip\_inflow\_crore | REAL | Monthly SIP inflow in crore |

| active\_sip\_accounts\_crore | REAL | Active SIP accounts in crore |

| new\_sip\_accounts\_lakh | REAL | New SIP accounts in lakh |

| sip\_aum\_lakh\_crore | REAL | SIP assets under management in lakh crore |

| yoy\_growth\_pct | REAL | Year-over-year SIP growth percentage |



\---



\## 5. Category Inflows



\*\*Source:\*\* `05\_category\_inflows.csv`  

\*\*Cleaned File:\*\* `data/processed/05\_category\_inflows.csv`  

\*\*Database Table:\*\* `category\_inflows`



| Column | Data Type | Description |

|---|---|---|

| month | DATE | Reporting month |

| category | TEXT | Mutual fund category |

| net\_inflow\_crore | REAL | Net investment inflow in crore |



\---



\## 6. Industry Folio Count



\*\*Source:\*\* `06\_industry\_folio\_count.csv`  

\*\*Cleaned File:\*\* `data/processed/06\_industry\_folio\_count.csv`  

\*\*Database Table:\*\* `industry\_folio\_count`



| Column | Data Type | Description |

|---|---|---|

| month | DATE | Reporting month |

| total\_folios\_crore | REAL | Total folios in crore |

| equity\_folios\_crore | REAL | Equity folios in crore |

| debt\_folios\_crore | REAL | Debt folios in crore |

| hybrid\_folios\_crore | REAL | Hybrid folios in crore |

| others\_folios\_crore | REAL | Other category folios in crore |



\---



\## 7. Scheme Performance



\*\*Source:\*\* `07\_scheme\_performance.csv`  

\*\*Cleaned File:\*\* `data/processed/07\_scheme\_performance.csv`  

\*\*Database Table:\*\* `fact\_performance`



| Column | Data Type | Description |

|---|---|---|

| amfi\_code | INTEGER | AMFI scheme identifier |

| scheme\_name | TEXT | Scheme name |

| fund\_house | TEXT | Mutual fund company |

| category | TEXT | Scheme category |

| plan | TEXT | Investment plan |

| return\_1yr\_pct | REAL | One-year return percentage |

| return\_3yr\_pct | REAL | Three-year return percentage |

| return\_5yr\_pct | REAL | Five-year return percentage |

| benchmark\_3yr\_pct | REAL | Three-year benchmark return |

| alpha | REAL | Excess return relative to benchmark |

| beta | REAL | Sensitivity to market movements |

| sharpe\_ratio | REAL | Risk-adjusted return measure |

| sortino\_ratio | REAL | Downside-risk-adjusted return measure |

| std\_dev\_ann\_pct | REAL | Annualized standard deviation |

| max\_drawdown\_pct | REAL | Maximum peak-to-trough decline |

| aum\_crore | REAL | Scheme AUM in crore |

| expense\_ratio\_pct | REAL | Expense ratio percentage |

| morningstar\_rating | REAL | Morningstar rating |

| risk\_grade | TEXT | Scheme risk classification |



\---



\## 8. Investor Transactions



\*\*Source:\*\* `08\_investor\_transactions.csv`  

\*\*Cleaned File:\*\* `data/processed/08\_investor\_transactions.csv`  

\*\*Database Table:\*\* `fact\_transactions`



| Column | Data Type | Description |

|---|---|---|

| investor\_id | TEXT | Unique investor identifier |

| transaction\_date | DATE | Transaction date |

| amfi\_code | INTEGER | AMFI scheme identifier |

| transaction\_type | TEXT | SIP, Lumpsum or Redemption |

| amount\_inr | REAL | Transaction amount in INR |

| state | TEXT | Investor's state |

| city | TEXT | Investor's city |

| city\_tier | TEXT | City classification |

| age\_group | TEXT | Investor age group |

| gender | TEXT | Investor gender category |

| annual\_income\_lakh | REAL | Annual income in lakh |

| payment\_mode | TEXT | Transaction payment method |

| kyc\_status | TEXT | KYC verification status |



\---



\## 9. Portfolio Holdings



\*\*Source:\*\* `09\_portfolio\_holdings.csv`  

\*\*Cleaned File:\*\* `data/processed/09\_portfolio\_holdings.csv`  

\*\*Database Table:\*\* `portfolio\_holdings`



| Column | Data Type | Description |

|---|---|---|

| amfi\_code | INTEGER | AMFI scheme identifier |

| stock\_symbol | TEXT | Stock ticker symbol |

| stock\_name | TEXT | Company or stock name |

| sector | TEXT | Industry sector |

| weight\_pct | REAL | Stock weight in portfolio percentage |

| market\_value\_cr | REAL | Holding market value in crore |

| current\_price\_inr | REAL | Current stock price in INR |

| portfolio\_date | DATE | Portfolio reporting date |



\---



\## 10. Benchmark Indices



\*\*Source:\*\* `10\_benchmark\_indices.csv`  

\*\*Cleaned File:\*\* `data/processed/10\_benchmark\_indices.csv`  

\*\*Database Table:\*\* `benchmark\_indices`



| Column | Data Type | Description |

|---|---|---|

| date | DATE | Index observation date |

| index\_name | TEXT | Benchmark index name |

| close\_value | REAL | Closing index value |



\---



\## Database Schema



The SQLite database uses a star-schema design.



\### Dimension Tables



\- `dim\_fund`: Stores mutual fund scheme details.

\- `dim\_date`: Stores calendar information for analysis.



\### Fact Tables



\- `fact\_nav`: Stores historical NAV records.

\- `fact\_transactions`: Stores investor transaction records.

\- `fact\_performance`: Stores scheme performance metrics.

\- `fact\_aum`: Stores fund-house AUM information.



\### Additional Analytical Tables



\- `monthly\_sip\_inflows`

\- `category\_inflows`

\- `industry\_folio\_count`

\- `portfolio\_holdings`

\- `benchmark\_indices`



\### Key Relationships



\- `dim\_fund.fund\_id` → `fact\_nav.fund\_id`

\- `dim\_date.date\_key` → `fact\_nav.date\_key`

\- `dim\_fund.fund\_id` → `fact\_transactions.fund\_id`

\- `dim\_date.date\_key` → `fact\_transactions.date\_key`

\- `dim\_fund.fund\_id` → `fact\_performance.fund\_id`

\- `dim\_date.date\_key` → `fact\_aum.date\_key`



\---



\## Data Cleaning Summary



\- Parsed date columns into standard date format.

\- Converted numeric columns to appropriate numeric types.

\- Removed duplicate records where present.

\- Validated positive NAV values.

\- Standardized transaction types and KYC statuses.

\- Validated transaction amounts.

\- Checked expense ratios against the 0.1%–2.5% range.

\- Flagged unusual Sharpe and Sortino ratios for review.

\- Preserved unavailable SIP year-over-year growth values rather than fabricating data.

\- Preserved all original source files in `data/raw/`.



\## Final Deliverables



1\. Ten cleaned CSV datasets in `data/processed/`.

2\. SQLite database: `bluestock\_mf.db`.

3\. SQL schema: `sql/schema.sql`.

4\. Ten analytical queries: `sql/queries.sql`.

5\. Data dictionary: `data\_dictionary.md`.

6\. Data cleaning report: `reports/day2\_cleaning\_summary.md`.



\*\*Project:\*\* Mutual Fund Analytics  

\*\*Purpose:\*\* Analyze mutual fund performance, investor transactions, NAV trends, AUM, and industry-level investment patterns.



