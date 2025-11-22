import requests
import pandas as pd
from datetime import datetime, timezone
import json
import os

BASE_URL = "https://api.openbrewerydb.org/v1/breweries"

def fetch_page(page=1, per_page=50):
    params = {"page": page, "per_page": per_page}
    r = requests.get(BASE_URL, params=params, timeout=30)
    r.raise_for_status()
    return r.json()

def main():
    os.makedirs("data/bronze", exist_ok=True)
    os.makedirs("data/silver", exist_ok=True)

    all_items = []
    page = 1
    per_page = 50

    while True:
        data = fetch_page(page, per_page)
        if not data:
            break
        print(f"Fetched page {page}, items={len(data)}")
        all_items.extend(data)
        page += 1

    # Save raw JSON
    ts = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    raw_path = f"data/bronze/breweries_raw_{ts}.json"

    with open(raw_path, "w") as f:
        json.dump(all_items, f, indent=2)

    # To parquet
    df = pd.json_normalize(all_items)
    df["ingested_at"] = datetime.now(timezone.utc).isoformat()

    date_str = datetime.now(timezone.utc).strftime("%Y%m%d")
    silver_path = f"data/silver/breweries_{date_str}.parquet"

    df.to_parquet(silver_path, index=False)

    print("Saved parquet:", silver_path)
    print("Rows:", len(df))

if __name__ == "__main__":
    main()