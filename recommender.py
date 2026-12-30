
from pathlib import Path
import pandas as pd
import numpy as np

PROJECT_DIR = Path(__file__).resolve().parent
DATA_DIR = PROJECT_DIR / "data" / "processed"

funds = pd.read_csv(DATA_DIR / "01_fund_master.csv")
nav = pd.read_csv(DATA_DIR / "02_nav_history.csv")

nav["date"] = pd.to_datetime(nav["date"])
nav = nav.sort_values(["amfi_code", "date"])

nav["daily_return"] = nav.groupby("amfi_code")["nav"].pct_change()

# Calculate annualized Sharpe ratio
risk_free_daily = (1 + 0.065) ** (1 / 252) - 1

sharpe = nav.groupby("amfi_code")["daily_return"].agg(
    ["mean", "std"]
).reset_index()

sharpe["sharpe_ratio"] = (
    (sharpe["mean"] - risk_free_daily)
    / sharpe["std"]
) * np.sqrt(252)

# Merge fund details
recommendations = funds.merge(
    sharpe[["amfi_code", "sharpe_ratio"]],
    on="amfi_code",
    how="inner"
)

risk_mapping = {
    "Low": ["Low"],
    "Moderate": ["Moderate"],
    "High": ["High"]
}

print("\nMUTUAL FUND RECOMMENDER")
print("-----------------------")

choice = input("Enter risk appetite (Low / Moderate / High): ").strip().title()

if choice not in risk_mapping:
    print("Invalid choice. Please enter Low, Moderate, or High.")
else:
    result = recommendations[
        recommendations["risk_category"].isin(risk_mapping[choice])
    ].sort_values("sharpe_ratio", ascending=False).head(3)

    print("\nTop 3 recommended funds for", choice, "risk appetite:")
    print(
        result[["scheme_name", "risk_category", "sharpe_ratio"]]
        .to_string(index=False)
    )
