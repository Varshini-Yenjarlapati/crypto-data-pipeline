# src/analyze.py
import logging
import pandas as pd
import matplotlib.pyplot as plt
from src.utils.db import get_mongo_client
from src.config import DB_NAME, COLLECTION_NAME

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def fetch_data_from_mongo(limit=1000):

    logging.info("Connecting to MongoDB...")
    client = get_mongo_client()
    db = client[DB_NAME]
    collection = db[COLLECTION_NAME]

    docs = list(collection.find().sort("last_updated", -1).limit(limit))
    client.close()
    
    if not docs:
        logging.warning("No documents found in MongoDB.")
        return pd.DataFrame()
    
    df = pd.DataFrame(docs)
    logging.info("Fetched %d documents from MongoDB.", len(df))
    return df

def plot_prices(df):

    if df.empty:
        logging.warning("No data to plot.")
        return

    # Ensure last_updated is datetime
    df["last_updated"] = pd.to_datetime(df["last_updated"], errors="coerce")
    df["last_updated"] = df["last_updated"].dt.tz_localize(None)
    df = df.dropna(subset=["last_updated", "current_price"])
    
    if df.empty:
        logging.warning("No valid data to plot after cleaning.")
        return

    plt.figure(figsize=(10, 6))
    
    # Plot each crypto symbol separately
    for symbol in df["symbol"].unique():
        symbol_df = df[df["symbol"] == symbol]
        plt.plot(symbol_df["last_updated"], symbol_df["current_price"],marker='o', label=symbol)

    plt.xlabel("Time")
    plt.ylabel("Price (USD)")
    plt.title("Cryptocurrency Prices Over Time")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    
    # Save plot
    plt.savefig("data/crypto_prices.png")
    logging.info("Saved price plot to data/crypto_prices.png")
    plt.show()

def main():
    df = fetch_data_from_mongo()
    plot_prices(df)

if __name__ == "__main__":
    main()
