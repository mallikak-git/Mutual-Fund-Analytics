"""Fetch live/latest NAV history from mfapi.in for six mutual-fund schemes."""
from pathlib import Path
from datetime import datetime, timezone
import requests
import pandas as pd

ROOT = Path(__file__).resolve().parent
RAW = ROOT / "data" / "raw"
BASE_URL = "https://api.mfapi.in/mf/{}"
SCHEMES = {
    "HDFC Top 100 Direct": "125497",
    "SBI Bluechip": "119551",
    "ICICI Bluechip": "120503",
    "Nippon Large Cap": "118632",
    "Axis Bluechip": "119092",
    "Kotak Bluechip": "120841",
}


def fetch_scheme(name: str, code: str) -> pd.DataFrame:
    response = requests.get(BASE_URL.format(code), timeout=30)
    response.raise_for_status()
    payload = response.json()
    if not isinstance(payload, dict) or "data" not in payload:
        raise ValueError(f"Unexpected API response for {name} ({code})")
    rows = payload["data"]
    if not isinstance(rows, list) or not rows:
        raise ValueError(f"No NAV records returned for {name} ({code})")
    df = pd.DataFrame(rows)
    required = {"date", "nav"}
    if not required.issubset(df.columns):
        raise ValueError(f"Missing expected fields {required - set(df.columns)} for {name}")
    df["scheme_code"] = int(code)
    df["scheme_name"] = name
    df["date"] = pd.to_datetime(df["date"], format="%d-%m-%Y", errors="coerce")
    df["nav"] = pd.to_numeric(df["nav"], errors="coerce")
    df["fetched_at_utc"] = datetime.now(timezone.utc).isoformat()
    return df


def main() -> None:
    RAW.mkdir(parents=True, exist_ok=True)
    all_frames = []
    for name, code in SCHEMES.items():
        try:
            df = fetch_scheme(name, code)
            safe_name = name.lower().replace(" ", "_")
            output = RAW / f"live_nav_{code}_{safe_name}.csv"
            df.to_csv(output, index=False)
            all_frames.append(df)
            print(f"{name} [{code}]: {len(df):,} rows | latest NAV date: {df['date'].max().date()} | saved {output}")
        except (requests.RequestException, ValueError, KeyError) as exc:
            print(f"ERROR: {name} [{code}]: {exc}")
    if all_frames:
        combined = pd.concat(all_frames, ignore_index=True)
        combined.to_csv(RAW / "live_nav_all_schemes.csv", index=False)
        print(f"Combined file saved: {RAW / 'live_nav_all_schemes.csv'} ({len(combined):,} rows)")
    if len(all_frames) != len(SCHEMES):
        raise SystemExit(f"Only {len(all_frames)} of {len(SCHEMES)} scheme requests succeeded.")


if __name__ == "__main__":
    main()
