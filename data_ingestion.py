"""Day 1 ingestion and basic quality checks for the Bluestock MF capstone.

Place the ten supplied CSV files in data/raw/ using the filenames below, then run:
    python data_ingestion.py
"""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent
RAW = ROOT / "data" / "raw"
PROCESSED = ROOT / "data" / "processed"
REPORTS = ROOT / "reports"

DATASETS = {
    "fund_master": "01_fund_master.csv",
    "nav_history": "02_nav_history.csv",
    "aum_by_fund_house": "03_aum_by_fund_house.csv",
    "monthly_sip_inflows": "04_monthly_sip_inflows.csv",
    "category_inflows": "05_category_inflows.csv",
    "industry_folio_count": "06_industry_folio_count.csv",
    "scheme_performance": "07_scheme_performance.csv",
    "investor_transactions": "08_investor_transactions.csv",
    "portfolio_holdings": "09_portfolio_holdings.csv",
    "benchmark_indices": "10_benchmark_indices.csv",
}


def read_csv_safely(path: Path) -> pd.DataFrame:
    """Read CSV while allowing common UTF-8 BOM and delimiter variations."""
    try:
        return pd.read_csv(path, encoding="utf-8-sig")
    except UnicodeDecodeError:
        return pd.read_csv(path, encoding="latin-1")


def find_column(df: pd.DataFrame, candidates: list[str]) -> str | None:
    normalized = {str(c).strip().lower().replace(" ", "_"): c for c in df.columns}
    for candidate in candidates:
        key = candidate.lower().replace(" ", "_")
        if key in normalized:
            return normalized[key]
    for key, original in normalized.items():
        if any(candidate.lower().replace(" ", "_") in key for candidate in candidates):
            return original
    return None


def main() -> None:
    RAW.mkdir(parents=True, exist_ok=True)
    PROCESSED.mkdir(parents=True, exist_ok=True)
    REPORTS.mkdir(parents=True, exist_ok=True)
    missing = [filename for filename in DATASETS.values() if not (RAW / filename).exists()]
    if missing:
        raise FileNotFoundError(
            "Missing supplied CSV files in data/raw/: " + ", ".join(missing)
            + "\nDownload/copy all ten provided CSVs into data/raw/ and rerun."
        )

    frames: dict[str, pd.DataFrame] = {}
    anomaly_lines: list[str] = ["# Day 1 data quality summary", ""]
    for name, filename in DATASETS.items():
        path = RAW / filename
        df = read_csv_safely(path)
        frames[name] = df
        print("\n" + "=" * 88)
        print(f"DATASET: {name} ({filename})")
        print("Shape:", df.shape)
        print("Dtypes:\n", df.dtypes.to_string())
        print("Head:\n", df.head().to_string(index=False))

        blank_cells = int(df.isna().sum().sum())
        duplicate_rows = int(df.duplicated().sum())
        all_blank_rows = int(df.isna().all(axis=1).sum())
        anomaly_lines += [
            f"## {name}",
            f"- Rows: {len(df):,}; columns: {len(df.columns)}",
            f"- Missing cells: {blank_cells:,}; duplicate rows: {duplicate_rows:,}; fully blank rows: {all_blank_rows:,}",
            f"- Columns: {', '.join(map(str, df.columns))}",
            "",
        ]
        if duplicate_rows:
            print(f"ANOMALY: {duplicate_rows} duplicate rows")
        if blank_cells:
            print(f"ANOMALY: {blank_cells} missing cells")

    master, nav = frames["fund_master"], frames["nav_history"]
    print("\n" + "=" * 88 + "\nFUND MASTER EXPLORATION")
    for label, candidates in {
        "fund houses": ["fund_house", "fund_house_name", "amc", "amc_name"],
        "categories": ["category", "fund_category"],
        "sub-categories": ["sub_category", "subcategory", "scheme_category"],
        "risk grades": ["risk_grade", "risk_level", "riskometer", "risk"],
    }.items():
        col = find_column(master, candidates)
        if col:
            vals = sorted(master[col].dropna().astype(str).unique().tolist())
            print(f"Unique {label} ({len(vals)}):", vals)
            anomaly_lines.append(f"- Unique {label} ({len(vals)}): {', '.join(vals)}")
        else:
            print(f"Could not identify {label} column. Available columns: {list(master.columns)}")
            anomaly_lines.append(f"- Could not identify {label} column; inspect fund_master headers.")

    master_code = find_column(master, ["scheme_code", "amfi_code", "schemeid", "scheme_id"])
    nav_code = find_column(nav, ["scheme_code", "amfi_code", "schemeid", "scheme_id"])
    if master_code and nav_code:
        m_codes = set(pd.to_numeric(master[master_code], errors="coerce").dropna().astype("int64"))
        n_codes = set(pd.to_numeric(nav[nav_code], errors="coerce").dropna().astype("int64"))
        missing_in_nav = sorted(m_codes - n_codes)
        extra_in_nav = sorted(n_codes - m_codes)
        print(f"\nAMFI code validation: master={len(m_codes)}, NAV={len(n_codes)}")
        print(f"Codes in fund_master but absent from nav_history ({len(missing_in_nav)}):", missing_in_nav[:50])
        print(f"Codes in nav_history but absent from fund_master ({len(extra_in_nav)}):", extra_in_nav[:50])
        anomaly_lines += [
            "", "## AMFI scheme-code validation",
            f"- Distinct codes in fund_master: {len(m_codes)}",
            f"- Distinct codes in nav_history: {len(n_codes)}",
            f"- Master codes absent from NAV history: {len(missing_in_nav)}",
            f"- NAV codes absent from fund master: {len(extra_in_nav)}",
            f"- Missing master codes (first 100): {missing_in_nav[:100]}",
            "- Note: AMFI scheme codes are identifiers, not a documented field-by-field encoding of AMC/category/plan. Treat them as keys; derive attributes from master data.",
        ]
    else:
        print("\nCould not validate codes: scheme-code column not found in one or both tables.")
        anomaly_lines += ["", "## AMFI scheme-code validation", "- Not run: scheme-code column not identified in one or both tables."]

    report_path = REPORTS / "day1_data_quality_summary.md"
    report_path.write_text("\n".join(anomaly_lines) + "\n", encoding="utf-8")
    print(f"\nSaved data quality summary: {report_path}")


if __name__ == "__main__":
    main()
