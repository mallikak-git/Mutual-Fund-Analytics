
from pathlib import Path
import pandas as pd
from sqlalchemy import create_engine, event, text

# ------------------------------------------------
# 1. PATHS AND DATABASE CONNECTION
# ------------------------------------------------

ROOT = Path(__file__).resolve().parent
PROCESSED = ROOT / "data" / "processed"
SQL_FOLDER = ROOT / "sql"

DB_PATH = ROOT / "bluestock_mf.db"
SCHEMA_PATH = SQL_FOLDER / "schema.sql"

engine = create_engine(f"sqlite:///{DB_PATH}")

# Enable foreign key validation for SQLite connections
@event.listens_for(engine, "connect")
def enable_foreign_keys(dbapi_connection, connection_record):
    cursor = dbapi_connection.cursor()
    cursor.execute("PRAGMA foreign_keys=ON")
    cursor.close()


def load_csv(filename):
    return pd.read_csv(PROCESSED / filename)


def add_date_key(df, column):
    df = df.copy()
    dates = pd.to_datetime(df[column], errors="coerce")
    df["date_key"] = dates.dt.strftime("%Y%m%d").astype("int64")
    return df


# ------------------------------------------------
# 2. CREATE DATABASE TABLES
# ------------------------------------------------

print("\n1. Creating database schema...")

schema = SCHEMA_PATH.read_text(encoding="utf-8")

with engine.begin() as connection:
    for statement in schema.split(";"):
        if statement.strip():
            connection.exec_driver_sql(statement)

print("Six star-schema tables created.")


# ------------------------------------------------
# 3. LOAD FUND DIMENSION
# ------------------------------------------------

print("\n2. Loading fund dimension...")

funds = load_csv("01_fund_master.csv")
funds.to_sql(
    "dim_fund",
    engine,
    if_exists="append",
    index=False
)

fund_map = pd.read_sql(
    "SELECT fund_id, amfi_code FROM dim_fund",
    engine
)

print(f"Funds loaded: {len(funds)}")


# ------------------------------------------------
# 4. CREATE AND LOAD DATE DIMENSION
# ------------------------------------------------

print("\n3. Creating date dimension...")

date_sources = [
    ("02_nav_history.csv", "date"),
    ("03_aum_by_fund_house.csv", "date"),
    ("04_monthly_sip_inflows.csv", "month"),
    ("05_category_inflows.csv", "month"),
    ("06_industry_folio_count.csv", "month"),
    ("08_investor_transactions.csv", "transaction_date"),
    ("09_portfolio_holdings.csv", "portfolio_date"),
    ("10_benchmark_indices.csv", "date")
]

all_dates = []

for filename, column in date_sources:
    df = load_csv(filename)
    dates = pd.to_datetime(df[column], errors="coerce").dropna()
    all_dates.extend(dates.dt.normalize().tolist())

unique_dates = sorted(set(all_dates))

dim_date = pd.DataFrame({"full_date": unique_dates})
dim_date["full_date"] = dim_date["full_date"].dt.strftime("%Y-%m-%d")

date_values = pd.to_datetime(dim_date["full_date"])

dim_date.insert(
    0,
    "date_key",
    date_values.dt.strftime("%Y%m%d").astype("int64")
)

dim_date["year"] = date_values.dt.year
dim_date["quarter"] = date_values.dt.quarter
dim_date["month"] = date_values.dt.month
dim_date["month_name"] = date_values.dt.month_name()
dim_date["day"] = date_values.dt.day

dim_date.to_sql(
    "dim_date",
    engine,
    if_exists="append",
    index=False
)

print(f"Dates loaded: {len(dim_date)}")


# ------------------------------------------------
# 5. LOAD NAV FACT
# ------------------------------------------------

print("\n4. Loading NAV fact table...")

nav = load_csv("02_nav_history.csv")
nav = add_date_key(nav, "date")
nav = nav.merge(fund_map, on="amfi_code", how="inner")

fact_nav = nav[["fund_id", "date_key", "nav"]]

fact_nav.to_sql(
    "fact_nav",
    engine,
    if_exists="append",
    index=False
)

print(f"NAV records loaded: {len(fact_nav):,}")


# ------------------------------------------------
# 6. LOAD TRANSACTIONS FACT
# ------------------------------------------------

print("\n5. Loading transactions fact table...")

transactions = load_csv("08_investor_transactions.csv")
transactions = add_date_key(transactions, "transaction_date")
transactions = transactions.merge(
    fund_map,
    on="amfi_code",
    how="inner"
)

transactions["investor_id"] = transactions["investor_id"].astype(str)

fact_transactions = transactions[
    [
        "investor_id", "fund_id", "date_key",
        "transaction_type", "amount_inr",
        "state", "city", "city_tier",
        "age_group", "gender", "annual_income_lakh",
        "payment_mode", "kyc_status"
    ]
]

fact_transactions.to_sql(
    "fact_transactions",
    engine,
    if_exists="append",
    index=False
)

print(f"Transactions loaded: {len(fact_transactions):,}")


# ------------------------------------------------
# 7. LOAD PERFORMANCE FACT
# ------------------------------------------------

print("\n6. Loading performance fact table...")

performance = load_csv("07_scheme_performance.csv")
performance = performance.merge(
    fund_map,
    on="amfi_code",
    how="inner"
)

fact_performance = performance[
    [
        "fund_id",
        "return_1yr_pct", "return_3yr_pct",
        "return_5yr_pct", "benchmark_3yr_pct",
        "alpha", "beta", "sharpe_ratio",
        "sortino_ratio", "std_dev_ann_pct",
        "max_drawdown_pct", "aum_crore",
        "expense_ratio_pct", "morningstar_rating",
        "risk_grade"
    ]
]

fact_performance.to_sql(
    "fact_performance",
    engine,
    if_exists="append",
    index=False
)

print(f"Performance records loaded: {len(fact_performance)}")


# ------------------------------------------------
# 8. LOAD AUM FACT
# ------------------------------------------------

print("\n7. Loading AUM fact table...")

aum = load_csv("03_aum_by_fund_house.csv")
aum = add_date_key(aum, "date")

fact_aum = aum[
    [
        "date_key", "fund_house",
        "aum_lakh_crore", "aum_crore",
        "num_schemes"
    ]
]

fact_aum.to_sql(
    "fact_aum",
    engine,
    if_exists="append",
    index=False
)

print(f"AUM records loaded: {len(fact_aum)}")


# ------------------------------------------------
# 9. LOAD THE OTHER FIVE ANALYTICAL DATASETS
# ------------------------------------------------

print("\n8. Loading additional analytical datasets...")

extra_tables = {
    "04_monthly_sip_inflows.csv": "monthly_sip_inflows",
    "05_category_inflows.csv": "category_inflows",
    "06_industry_folio_count.csv": "industry_folio_count",
    "09_portfolio_holdings.csv": "portfolio_holdings",
    "10_benchmark_indices.csv": "benchmark_indices"
}

for filename, table_name in extra_tables.items():
    df = load_csv(filename)

    df.to_sql(
        table_name,
        engine,
        if_exists="append",
        index=False
    )

    print(f"{table_name}: {len(df):,} rows loaded")


# ------------------------------------------------
# 10. VERIFY DATABASE ROW COUNTS
# ------------------------------------------------

print("\n9. Verifying database row counts...")

tables = [
    "dim_fund",
    "dim_date",
    "fact_nav",
    "fact_transactions",
    "fact_performance",
    "fact_aum",
    "monthly_sip_inflows",
    "category_inflows",
    "industry_folio_count",
    "portfolio_holdings",
    "benchmark_indices"
]

print("\nDATABASE TABLE SUMMARY")
print("-" * 45)

with engine.connect() as connection:
    for table in tables:
        count = connection.execute(
            text(f"SELECT COUNT(*) FROM {table}")
        ).scalar_one()

        print(f"{table:<30} {count:>10,}")

print("\n" + "=" * 45)
print("DATABASE LOADING COMPLETED")
print("=" * 45)
print(f"Database location: {DB_PATH}")

engine.dispose()
