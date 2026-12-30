
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent
RAW = ROOT / "data" / "raw"
PROCESSED = ROOT / "data" / "processed"
PROCESSED.mkdir(parents=True, exist_ok=True)

report = []


def load_csv(filename):
    return pd.read_csv(RAW / filename)


def save_clean(df, filename):
    path = PROCESSED / filename
    df.to_csv(path, index=False)
    print(f"Saved {filename}: {len(df):,} rows")


def clean_dates(df, columns):
    for col in columns:
        original = len(df)
        df[col] = pd.to_datetime(df[col], errors="coerce")
        invalid = int(df[col].isna().sum())
        if invalid:
            df = df.dropna(subset=[col]).copy()
        report.append(f"{col}: {invalid} invalid dates removed")
    return df


def clean_numeric(df, columns):
    for col in columns:
        original_missing = int(df[col].isna().sum())
        df[col] = pd.to_numeric(df[col], errors="coerce")
        new_invalid = int(df[col].isna().sum()) - original_missing
        report.append(f"{col}: {new_invalid} non-numeric values converted to missing")
    return df


def remove_duplicates(df, name):
    before = len(df)
    df = df.drop_duplicates().copy()
    removed = before - len(df)
    report.append(f"{name}: {removed} duplicate rows removed")
    return df


# 1. FUND MASTER
print("\n1. Cleaning fund master...")
df = load_csv("01_fund_master.csv")
df = clean_dates(df, ["launch_date"])
df = clean_numeric(df, [
    "amfi_code", "expense_ratio_pct", "exit_load_pct",
    "min_sip_amount", "min_lumpsum_amount"
])
df = remove_duplicates(df, "fund_master")
df = df.sort_values("amfi_code")
save_clean(df, "01_fund_master.csv")


# 2. NAV HISTORY
print("\n2. Cleaning NAV history...")
df = load_csv("02_nav_history.csv")
df = clean_dates(df, ["date"])
df = clean_numeric(df, ["amfi_code", "nav"])

df = df.sort_values(["amfi_code", "date"])
missing_before = int(df["nav"].isna().sum())

df["nav"] = df.groupby("amfi_code")["nav"].ffill()

filled = missing_before - int(df["nav"].isna().sum())
report.append(f"NAV values forward-filled: {filled}")

invalid_nav = int((df["nav"] <= 0).sum())
report.append(f"Invalid NAV values removed: {invalid_nav}")
df = df.dropna(subset=["nav"])
df = df[df["nav"] > 0].copy()

df = remove_duplicates(df, "nav_history")
df = df.sort_values(["amfi_code", "date"])
save_clean(df, "02_nav_history.csv")


# 3. AUM BY FUND HOUSE
print("\n3. Cleaning AUM...")
df = load_csv("03_aum_by_fund_house.csv")
df = clean_dates(df, ["date"])
df = clean_numeric(df, [
    "aum_lakh_crore", "aum_crore", "num_schemes"
])
df = remove_duplicates(df, "aum_by_fund_house")
df = df.sort_values(["date", "fund_house"])
save_clean(df, "03_aum_by_fund_house.csv")


# 4. MONTHLY SIP INFLOWS
print("\n4. Cleaning monthly SIP inflows...")
df = load_csv("04_monthly_sip_inflows.csv")
df = clean_dates(df, ["month"])
df = clean_numeric(df, [
    "sip_inflow_crore",
    "active_sip_accounts_crore",
    "new_sip_accounts_lakh",
    "sip_aum_lakh_crore",
    "yoy_growth_pct"
])
# Keep unavailable YoY values as missing.
df = remove_duplicates(df, "monthly_sip_inflows")
df = df.sort_values("month")
save_clean(df, "04_monthly_sip_inflows.csv")


# 5. CATEGORY INFLOWS
print("\n5. Cleaning category inflows...")
df = load_csv("05_category_inflows.csv")
df = clean_dates(df, ["month"])
df = clean_numeric(df, ["net_inflow_crore"])
df = remove_duplicates(df, "category_inflows")
df = df.sort_values(["month", "category"])
save_clean(df, "05_category_inflows.csv")


# 6. INDUSTRY FOLIO COUNT
print("\n6. Cleaning industry folio count...")
df = load_csv("06_industry_folio_count.csv")
df = clean_dates(df, ["month"])
df = clean_numeric(df, [
    "total_folios_crore",
    "equity_folios_crore",
    "debt_folios_crore",
    "hybrid_folios_crore",
    "others_folios_crore"
])
df = remove_duplicates(df, "industry_folio_count")
df = df.sort_values("month")
save_clean(df, "06_industry_folio_count.csv")


# 7. SCHEME PERFORMANCE
print("\n7. Cleaning scheme performance...")
df = load_csv("07_scheme_performance.csv")

performance_columns = [
    "return_1yr_pct", "return_3yr_pct", "return_5yr_pct",
    "benchmark_3yr_pct", "alpha", "beta",
    "sharpe_ratio", "sortino_ratio",
    "std_dev_ann_pct", "max_drawdown_pct",
    "aum_crore", "expense_ratio_pct", "morningstar_rating"
]

df = clean_numeric(df, ["amfi_code"] + performance_columns)

# Flag unusual performance metrics for review.
unusual_sharpe = int((df["sharpe_ratio"].abs() > 5).sum())
unusual_sortino = int((df["sortino_ratio"].abs() > 5).sum())

report.append(f"Unusual Sharpe ratios (absolute value > 5): {unusual_sharpe}")
report.append(f"Unusual Sortino ratios (absolute value > 5): {unusual_sortino}")

expense_invalid = (
    (df["expense_ratio_pct"] < 0.1) |
    (df["expense_ratio_pct"] > 2.5)
)
report.append(
    f"Expense ratios outside 0.1%-2.5%: {int(expense_invalid.sum())}"
)

df = remove_duplicates(df, "scheme_performance")
df = df.sort_values("amfi_code")
save_clean(df, "07_scheme_performance.csv")


# 8. INVESTOR TRANSACTIONS
print("\n8. Cleaning investor transactions...")
df = load_csv("08_investor_transactions.csv")
df = clean_dates(df, ["transaction_date"])

df = clean_numeric(df, [
    "amfi_code", "amount_inr", "annual_income_lakh"
])

df["transaction_type"] = (
    df["transaction_type"].astype("string").str.strip().str.upper()
)

type_mapping = {
    "SIP": "SIP",
    "LUMPSUM": "Lumpsum",
    "REDEMPTION": "Redemption"
}
df["transaction_type"] = df["transaction_type"].map(type_mapping)

df["kyc_status"] = (
    df["kyc_status"].astype("string").str.strip().str.title()
)

valid_kyc = ["Verified", "Pending"]
invalid_kyc = ~df["kyc_status"].isin(valid_kyc)

report.append(f"Invalid KYC statuses: {int(invalid_kyc.sum())}")

valid_types = ["SIP", "Lumpsum", "Redemption"]
invalid_types = ~df["transaction_type"].isin(valid_types)

report.append(f"Invalid transaction types: {int(invalid_types.sum())}")

invalid_amount = df["amount_inr"].isna() | (df["amount_inr"] <= 0)
report.append(f"Invalid transaction amounts removed: {int(invalid_amount.sum())}")

df = df[
    ~invalid_amount &
    ~invalid_types &
    ~invalid_kyc
].copy()

df = remove_duplicates(df, "investor_transactions")
df = df.sort_values(["transaction_date", "investor_id"])
save_clean(df, "08_investor_transactions.csv")


# 9. PORTFOLIO HOLDINGS
print("\n9. Cleaning portfolio holdings...")
df = load_csv("09_portfolio_holdings.csv")
df = clean_dates(df, ["portfolio_date"])
df = clean_numeric(df, [
    "amfi_code", "weight_pct",
    "market_value_cr", "current_price_inr"
])
df = remove_duplicates(df, "portfolio_holdings")
df = df.sort_values(["amfi_code", "stock_symbol"])
save_clean(df, "09_portfolio_holdings.csv")


# 10. BENCHMARK INDICES
print("\n10. Cleaning benchmark indices...")
df = load_csv("10_benchmark_indices.csv")
df = clean_dates(df, ["date"])
df = clean_numeric(df, ["close_value"])
df = df[df["close_value"] > 0].copy()
df = remove_duplicates(df, "benchmark_indices")
df = df.sort_values(["index_name", "date"])
save_clean(df, "10_benchmark_indices.csv")


# GENERATE CLEANING REPORT
report_path = ROOT / "reports" / "day2_cleaning_summary.md"
report_path.parent.mkdir(parents=True, exist_ok=True)

with open(report_path, "w", encoding="utf-8") as file:
    file.write("# Day 2 - Data Cleaning Summary\n\n")
    file.write("## Cleaning operations\n\n")
    for item in report:
        file.write(f"- {item}\n")

    file.write("\n## Output datasets\n\n")
    file.write("All 10 cleaned CSV files are stored in `data/processed/`.\n")
    file.write("\nOriginal source files in `data/raw/` were preserved.\n")

print("\n" + "=" * 50)
print("DAY 2 DATA CLEANING COMPLETED")
print("=" * 50)
print("Cleaned datasets:", len(list(PROCESSED.glob("*.csv"))))
print("Cleaning report:", report_path)
