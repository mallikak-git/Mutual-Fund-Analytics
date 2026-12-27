# Mutual Fund Analytics — Day 1: Data Ingestion

## Project layout

- `data/raw/` — ten supplied source CSVs and fetched NAV snapshots.
- `data/processed/` — reserved for cleaned/derived datasets.
- `notebooks/` — exploratory notebooks.
- `sql/` — SQL scripts.
- `dashboard/` — dashboard application.
- `reports/` — data-quality report and project documents.

## Setup

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Add the supplied datasets

Place the ten CSV files in `data/raw/` with these exact names:

1. `01_fund_master.csv`
2. `02_nav_history.csv`
3. `03_aum_by_fund_house.csv`
4. `04_monthly_sip_inflows.csv`
5. `05_category_inflows.csv`
6. `06_industry_folio_count.csv`
7. `07_scheme_performance.csv`
8. `08_investor_transactions.csv`
9. `09_portfolio_holdings.csv`
10. `10_benchmark_indices.csv`

## Day 1 run order

```bash
python download_datasets.py
python data_ingestion.py
python live_nav_fetch.py
```

`data_ingestion.py` prints each dataset's shape, dtypes, and first five rows, checks missing/duplicate rows, explores fund-master dimensions, validates scheme codes, and writes `reports/day1_data_quality_summary.md`.

`live_nav_fetch.py` calls `https://api.mfapi.in/mf/{scheme_code}`, validates the response, and saves each scheme's NAV history plus a combined CSV in `data/raw/`.

## AMFI scheme codes

Use scheme codes as identifiers/keys for joining scheme-level data. Do not assume that digits in a code encode the fund house, category, plan, or risk grade; use the fund-master columns for those attributes.

## Git

```bash
git init
git add .
git commit -m "Day 1: Data ingestion complete"
# Create an empty GitHub repository, then add its HTTPS/SSH remote:
git remote add origin https://github.com/<YOUR_USERNAME>/<YOUR_REPOSITORY>.git
git branch -M main
git push -u origin main
```

Do not commit credentials, access tokens, or private investor-level data unless the project owner has explicitly approved publishing it. Review the supplied investor-transactions and portfolio-holdings files before making the repository public.
