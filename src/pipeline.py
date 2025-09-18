import os
import time
import logging
import argparse
from src.extract import fetch_crypto
from src.transform import transform_crypto
from src.load import load_to_mongo
from src.config import DEFAULT_IDS, DEFAULT_VS_CURRENCY


os.makedirs("logs", exist_ok=True)
# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("logs/pipeline.log"),   # logs will go here
        logging.StreamHandler()                     # still see logs in console
    ]
)

def run_cycle(ids, vs_currency):
    
    raw = fetch_crypto(ids=ids, vs_currency=vs_currency)
    df = transform_crypto(raw)
    load_to_mongo(df)

def main():
    parser = argparse.ArgumentParser(description="Crypto ETL pipeline")
    parser.add_argument("--once", action="store_true", help="Run one ETL cycle and exit")
    parser.add_argument("--interval", type=int, default=60, help="Seconds between cycles")
    parser.add_argument("--ids", type=str, default=DEFAULT_IDS, help="Comma-separated coin ids")
    parser.add_argument("--vs", type=str, default=DEFAULT_VS_CURRENCY, help="vs_currency (e.g., usd)")
    args = parser.parse_args()

    try:
        if args.once:
            logging.info("Running single ETL cycle")
            run_cycle(args.ids, args.vs)
        else:
            logging.info("Starting continuous ETL: interval=%ds ids=%s", args.interval, args.ids)
            while True:
                run_cycle(args.ids, args.vs)
                time.sleep(args.interval)
    except KeyboardInterrupt:
        logging.info("Pipeline stopped by user")

if __name__ == "__main__":
    main()
