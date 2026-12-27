"""Download the ten supplied Bluestock CSV datasets into data/raw/."""
from pathlib import Path
import requests

BASE = "https://assets.validstep.com/workspace/shared-datasets/3430cd3b-bd90-492f-8c47-7d03c166b37c/"
FILES = {
    "1788499983024-b042c300-01_fund_master.csv": "01_fund_master.csv",
    "1788499983331-4389156d-02_nav_history.csv": "02_nav_history.csv",
    "1788499984134-b0cbf625-03_aum_by_fund_house.csv": "03_aum_by_fund_house.csv",
    "1788499984405-d702a6c6-04_monthly_sip_inflows.csv": "04_monthly_sip_inflows.csv",
    "1788499984721-4b860901-05_category_inflows.csv": "05_category_inflows.csv",
    "1788499985036-da4a0c4a-06_industry_folio_count.csv": "06_industry_folio_count.csv",
    "1788499985420-bb134abf-07_scheme_performance.csv": "07_scheme_performance.csv",
    "1788499980509-304c1255-08_investor_transactions.csv": "08_investor_transactions.csv",
    "1788499982117-e3d6ab98-09_portfolio_holdings.csv": "09_portfolio_holdings.csv",
    "1788499982615-f9647ab2-10_benchmark_indices.csv": "10_benchmark_indices.csv",
}


def main():
    target = Path(__file__).resolve().parent / "data" / "raw"
    target.mkdir(parents=True, exist_ok=True)
    failures = []
    for source, filename in FILES.items():
        path = target / filename
        try:
            response = requests.get(BASE + source, timeout=60)
            response.raise_for_status()
            if not response.content:
                raise ValueError("empty response")
            path.write_bytes(response.content)
            print(f"Downloaded {filename}: {len(response.content):,} bytes")
        except Exception as exc:
            failures.append((filename, str(exc)))
            print(f"FAILED {filename}: {exc}")
    if failures:
        raise SystemExit(f"{len(failures)} dataset(s) failed to download; see messages above.")


if __name__ == "__main__":
    main()
