
from pathlib import Path
from sqlalchemy import create_engine, text
import pandas as pd

ROOT = Path(__file__).resolve().parent

DB_PATH = ROOT / "bluestock_mf.db"
QUERY_PATH = ROOT / "sql" / "queries.sql"

engine = create_engine(f"sqlite:///{DB_PATH}")

# Read SQL file
sql_content = QUERY_PATH.read_text(encoding="utf-8")

# Split into individual queries
queries = [
    query.strip()
    for query in sql_content.split(";")
    if query.strip()
]

print("\n" + "=" * 60)
print("MUTUAL FUND ANALYTICS - SQL QUERY RESULTS")
print("=" * 60)

with engine.connect() as connection:

    for index, query in enumerate(queries, start=1):

        # Remove SQL comments before execution
        cleaned_lines = [
            line for line in query.splitlines()
            if not line.strip().startswith("--")
        ]

        executable_query = "\n".join(cleaned_lines).strip()

        if not executable_query:
            continue

        print(f"\nQUERY {index}")
        print("-" * 60)

        try:
            result = pd.read_sql(
                text(executable_query),
                connection
            )

            if result.empty:
                print("No records returned.")

            else:
                print(result.to_string(index=False))

            print(f"\nRows returned: {len(result)}")

        except Exception as error:
            print("ERROR:", error)

print("\n" + "=" * 60)
print("SQL QUERY EXECUTION FINISHED")
print("=" * 60)

engine.dispose()
