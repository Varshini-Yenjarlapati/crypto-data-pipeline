import requests
import json
import os
from datetime import datetime
import logging
from src.config import DEFAULT_IDS, DEFAULT_VS_CURRENCY

DATA_RAW_DIR = "data/raw"
os.makedirs(DATA_RAW_DIR, exist_ok=True)

def fetch_crypto(ids=DEFAULT_IDS, vs_currency=DEFAULT_VS_CURRENCY):
    
    url = "https://api.coingecko.com/api/v3/coins/markets"
    params = {
        "vs_currency": vs_currency,
        "ids": ids,
        "order": "market_cap_desc",
        "per_page": 250,
        "page": 1,
        "sparkline": False
    }

    logging.info(f"Fetching data from CoinGecko: ids={ids}, vs_currency={vs_currency}")
    resp = requests.get(url, params=params, timeout=10)
    resp.raise_for_status()
    data = resp.json()

    # Save raw JSON to file (timestamped)
    fname = f"{DATA_RAW_DIR}/crypto_{datetime.utcnow().strftime('%Y%m%d_%H%M%S')}.json"
    with open(fname, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    logging.info(f"Fetched {len(data)} records and saved to {fname}")
    return data

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    fetch_crypto()