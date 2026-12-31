"""End-to-end ETL orchestrator for the Bluestock Mutual Fund Analytics project.

Runs the three existing ETL stages in order using project-relative paths and
reuses the existing scripts without duplicating business logic:
    1. data_ingestion.py   (data/raw -> reports/day1_data_quality_summary.md)
    2. data_cleaning.py    (data/raw -> data/processed/*.csv + reports/day2_cleaning_summary.md)
    3. load_database.py    (data/processed/*.csv -> fresh bluestock_mf.db)

Safety:
Because load_database.py appends rows using ``if_exists='append'``, this
orchestrator moves any existing ``bluestock_mf.db`` aside to a temporary backup
before stage 3 and restores it automatically if loading or verification fails.
"""

from __future__ import annotations

import argparse
import csv
import shutil
import sqlite3
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA_RAW = ROOT / "data" / "raw"
DATA_PROCESSED = ROOT / "data" / "processed"
DB_PATH = ROOT / "bluestock_mf.db"

STAGES = [
    ("Data Ingestion", ROOT / "data_ingestion.py"),
    ("Data Cleaning", ROOT / "data_cleaning.py"),
    ("Database Load", ROOT / "load_database.py"),
]

EXPECTED_CSVS = [
    "01_fund_master.csv",
    "02_nav_history.csv",
    "03_aum_by_fund_house.csv",
    "04_monthly_sip_inflows.csv",
    "05_category_inflows.csv",
    "06_industry_folio_count.csv",
    "07_scheme_performance.csv",
    "08_investor_transactions.csv",
    "09_portfolio_holdings.csv",
    "10_benchmark_indices.csv",
]


def count_csv_rows(path: Path) -> int:
    with path.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.reader(f)
        next(reader, None)  # header
        return sum(1 for _ in reader)


def snapshot_csv_counts() -> dict[str, int]:
    return {
        name: count_csv_rows(DATA_PROCESSED / name)
        for name in EXPECTED_CSVS
        if (DATA_PROCESSED / name).exists()
    }


def snapshot_db_counts(db_path: Path) -> dict[str, int]:
    if not db_path.exists():
        return {}
    con = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)
    try:
        tables = [
            row[0]
            for row in con.execute(
                "SELECT name FROM sqlite_master "
                "WHERE type='table' AND name NOT LIKE 'sqlite_%' "
                "ORDER BY name"
            )
        ]
        return {
            t: con.execute(f'SELECT COUNT(*) FROM "{t}"').fetchone()[0]
            for t in tables
        }
    finally:
        con.close()


def run_stage(label: str, script: Path) -> None:
    if not script.exists():
        raise FileNotFoundError(f"Missing stage script: {script}")
    print(f"\n=== [{label}] Running {script.name} ===")
    t0 = time.perf_counter()
    subprocess.run(
        [sys.executable, str(script)],
        cwd=str(ROOT),
        check=True,
    )
    print(f"=== [{label}] Completed in {time.perf_counter() - t0:.2f}s ===")


def main() -> int:
    parser = argparse.ArgumentParser(description="Run the Bluestock Mutual Fund Analytics ETL pipeline.")
    parser.add_argument("--dry-run", action="store_true", help="Check prerequisites and print stages without executing.")
    args = parser.parse_args()

    print(f"Project root: {ROOT}")
    print(f"Python executable: {sys.executable}")

    missing_raw = [name for name in EXPECTED_CSVS if not (DATA_RAW / name).exists()]
    if missing_raw:
        print(f"ERROR: Missing raw CSV files in {DATA_RAW}: {missing_raw}")
        return 1

    if args.dry_run:
        print("\nDry run — all 10 raw CSVs present. Stages to execute:")
        for i, (label, script) in enumerate(STAGES, 1):
            print(f"  {i}. {label}: {script.name} (exists={script.exists()})")
        return 0

    csv_before = snapshot_csv_counts()
    db_before = snapshot_db_counts(DB_PATH)

    # Stages 1 & 2: Ingestion and Cleaning
    run_stage(*STAGES[0])
    run_stage(*STAGES[1])

    # Verify processed CSVs
    csv_after = snapshot_csv_counts()
    missing_proc = [name for name in EXPECTED_CSVS if name not in csv_after]
    if missing_proc:
        print(f"ERROR: Missing processed CSVs after cleaning: {missing_proc}")
        return 1

    # Stage 3: Safe atomic database rebuild (since load_database.py uses if_exists='append')
    backup_db = ROOT / "bluestock_mf.db.pipeline_bak"
    if backup_db.exists():
        backup_db.unlink()

    if DB_PATH.exists():
        shutil.copy2(DB_PATH, backup_db)
        DB_PATH.unlink()

    try:
        run_stage(*STAGES[2])
        db_after = snapshot_db_counts(DB_PATH)
        if not db_after:
            raise RuntimeError("Loaded SQLite database contains no user tables.")
        if db_before and db_after != db_before:
            raise RuntimeError(
                f"SQLite row counts changed unexpectedly!\n"
                f"  Before: {db_before}\n"
                f"  After:  {db_after}"
            )
    except Exception as exc:
        print(f"ERROR during database load/verification: {exc}")
        if backup_db.exists():
            if DB_PATH.exists():
                DB_PATH.unlink()
            shutil.move(str(backup_db), str(DB_PATH))
            print("Restored previous bluestock_mf.db from backup.")
        return 1
    else:
        if backup_db.exists():
            backup_db.unlink()

    # Final verification summary
    print("\n=== PIPELINE VERIFICATION ===")
    print(f"Processed CSVs: {len(csv_after)}/{len(EXPECTED_CSVS)}")
    for name in EXPECTED_CSVS:
        prev = csv_before.get(name)
        curr = csv_after[name]
        flag = "OK" if prev in (None, curr) else f"CHANGED ({prev} -> {curr})"
        print(f"  {name}: {curr:,} rows [{flag}]")

    print(f"\nSQLite tables ({len(db_after)} total, {sum(db_after.values()):,} rows):")
    for tbl, cnt in db_after.items():
        prev = db_before.get(tbl)
        flag = "OK" if prev in (None, cnt) else f"CHANGED ({prev} -> {cnt})"
        print(f"  {tbl}: {cnt:,} rows [{flag}]")

    print("\nEnd-to-end ETL pipeline completed successfully!")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
