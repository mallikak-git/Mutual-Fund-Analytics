# Bluestock Mutual Fund Analytics — Capstone Project

End-to-end mutual fund analytics platform covering Python ETL, a normalised SQLite star-schema warehouse, exploratory & risk-adjusted performance analytics, advanced investor analytics, a CLI fund recommender, a four-page interactive Power BI (enhanced PBIR) dashboard, and executive reporting deliverables.

---

## Project Structure

```text
Mutual-Fund-Analytics/
├── data/
│   ├── raw/                             # 10 supplied source CSVs + mfapi.in live NAV snapshots (preserved)
│   └── processed/                       # 10 cleaned CSV datasets produced by data_cleaning.py
├── sql/
│   ├── schema.sql                       # SQLite star-schema DDL (PRAGMA foreign_keys = ON)
│   └── queries.sql                      # 10 analytical SQL queries
├── notebooks/
│   ├── EDA_Analysis.ipynb               # D3: Exploratory data analysis & 15 charts
│   ├── Performance_Analytics.ipynb      # D4: Returns, CAGR, volatility, Sharpe, Sortino, Alpha, Beta, scorecard
│   └── Advanced_Analytics.ipynb         # D6: VaR/CVaR, rolling Sharpe, cohorts, SIP continuity, HHI
├── bluestock_mf_dashboard.pbip          # D5: Main Power BI Project (Enhanced PBIR format)
├── bluestock_mf_dashboard.Report/       # 4 interactive pages (Industry, Performance, Investor, SIP & Market)
├── bluestock_mf_dashboard.SemanticModel/# TMDL semantic model (20 tables, 6 measures, DataFolderPath param)
├── dashboard_exports/                   # Exported PNG screenshots of all 4 Power BI pages
├── reports/
│   ├── Final_Report.pdf                 # D7: 14-page executive capstone report
│   ├── Presentation.pptx                # D7: 15-slide widescreen presentation
│   ├── fund_scorecard.csv               # 40-scheme composite ranking
│   ├── alpha_beta.csv                   # 40-scheme OLS Alpha, Beta & R² vs NIFTY100
│   ├── var_cvar_report.csv              # 40-scheme historical 95% daily VaR & CVaR
│   ├── *.png                            # 17 analytical charts
│   └── *.md                             # Data quality, cleaning & Alpha/Beta validation summaries
├── dashboard/                           # Reserved for optional Streamlit web app (Bonus B2)
├── run_pipeline.py                      # End-to-end ETL orchestrator (ingestion → cleaning → DB load)
├── download_datasets.py                 # Source dataset helper
├── data_ingestion.py                    # Stage 1: profiling & AMFI validation
├── data_cleaning.py                     # Stage 2: cleaning, typing & per-scheme NAV ffill
├── load_database.py                     # Stage 3: SQLite star-schema loader (bluestock_mf.db)
├── run_queries.py                       # Executes analytical SQL queries against bluestock_mf.db
├── live_nav_fetch.py                    # Manual live NAV pull from api.mfapi.in (6 schemes)
├── recommender.py                       # CLI Sharpe-ranked mutual fund recommender
└── requirements.txt                     # Python dependencies
```

---

## Setup

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1            # macOS/Linux: source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

*Dependencies:* `pandas`, `numpy`, `matplotlib`, `seaborn`, `plotly`, `sqlalchemy`, `requests`, `scipy`, `jupyter` *(plus optional `reportlab`, `python-pptx`, `pypdf` for regenerating PDF/PPTX reports).*

---

## Execution Order

### 1. Run the End-to-End ETL Pipeline
```powershell
python run_pipeline.py
```
`run_pipeline.py` runs the three existing stages in order using project-relative paths (`pathlib`):
1. `data_ingestion.py` — validates the 10 raw CSVs and writes `reports/day1_data_quality_summary.md`.
2. `data_cleaning.py` — outputs cleaned datasets to `data/processed/` and writes `reports/day2_cleaning_summary.md`.
3. `load_database.py` — safely rebuilds `bluestock_mf.db` (11 tables, 88,839 rows) with automatic rollback if loading or row-count verification fails.

Use `python run_pipeline.py --dry-run` to check prerequisites without executing.

### 2. Optional Scripts
```powershell
python run_queries.py        # Run analytical SQL queries from sql/queries.sql
python live_nav_fetch.py     # Fetch live NAV snapshots from https://api.mfapi.in/mf/{code}
python recommender.py        # Interactive CLI recommender (Low / Moderate / High risk)
```

### 3. Run Notebooks
Open Jupyter from either the repository root or `notebooks/`:
- `notebooks/EDA_Analysis.ipynb`
- `notebooks/Performance_Analytics.ipynb` *(pathlib root auto-detection; 43 cells, 0 errors)*
- `notebooks/Advanced_Analytics.ipynb`

---

## Opening the Power BI Dashboard

1. Open **`bluestock_mf_dashboard.pbip`** in Power BI Desktop (Enhanced PBIR format).
2. If you moved the project folder, update the single **`DataFolderPath`** parameter under **Transform data → Edit parameters** to point to `<project>\data\processed`, then click **Refresh**.
3. Pages included (**≥2 slicers on every page**):
   - **Page 1 — Industry Overview** (`Fund House`, `Snapshot Date` slicers)
   - **Page 2 — Fund Performance** (`Fund House`, `Category`, `Plan`, single-select `Scheme` & `Benchmark`, `Date Range` slicers; Base-100 growth chart)
   - **Page 3 — Investor Analytics** (`State`, `Age Group`, `City Tier` slicers)
   - **Page 4 — SIP & Market Trends** (`Date Range`, `Fund Category`, `Benchmark Index` slicers)

---

## Core Deliverables (D1–D7)

| ID | Deliverable | Location |
| :--- | :--- | :--- |
| D1 | ETL pipeline & orchestrator | `run_pipeline.py`, `data_ingestion.py`, `data_cleaning.py`, `load_database.py` |
| D2 | SQLite star-schema warehouse | `bluestock_mf.db` *(local, excluded by `.gitignore`)*, `sql/schema.sql`, `sql/queries.sql` |
| D3 | Exploratory data analysis | `notebooks/EDA_Analysis.ipynb`, `reports/01_*.png`–`15_*.png` |
| D4 | Performance metrics & CSVs | `notebooks/Performance_Analytics.ipynb`, `reports/fund_scorecard.csv`, `alpha_beta.csv`, `var_cvar_report.csv` |
| D5 | Interactive Power BI dashboard | `bluestock_mf_dashboard.pbip`, `dashboard_exports/Page1..Page4.png` |
| D6 | Advanced analytics & recommender | `notebooks/Advanced_Analytics.ipynb`, `recommender.py`, `reports/rolling_sharpe_chart.png` |
| D7 | Final report & presentation | `reports/Final_Report.pdf`, `reports/Presentation.pptx` |

### Key Methodology & Data-Quality Notes
- **Annualisation:** Trailing 1Y/3Y/5Y CAGR uses **calendar days / 365.25**; daily volatility, Sharpe, Sortino, Alpha, and tracking error use **252 trading days** (`Rf = 6.5% p.a.`).
- **Alpha/Beta disclosure:** Supplied NAV and `NIFTY100` daily returns show near-zero correlation (`−0.0023`); see `reports/alpha_beta_validation.md` before interpreting benchmark-relative sensitivities.
- **Git hygiene:** `*.db`, `*.pbix`, `.venv/`, `.pbi/`, and temporary `_backup_*/` folders are excluded via `.gitignore`.
