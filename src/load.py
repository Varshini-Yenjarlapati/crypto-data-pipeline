
from src.utils.db import get_mongo_client
from src.config import DB_NAME, COLLECTION_NAME
import logging
import pandas as pd

def load_to_mongo(df, db_name=DB_NAME, collection_name=COLLECTION_NAME):
    
    if df is None or df.empty:
        logging.info("No records to load.")
        return

    client = get_mongo_client()
    db = client[db_name]
    coll = db[collection_name]

    # Convert DataFrame to dictionary records
    docs = df.to_dict(orient="records")


    for rec in docs:
        if "last_updated" not in rec or rec["last_updated"] is None:
            rec["last_updated"] = pd.Timestamp.utcnow()  # fallback to current UTC timestamp

    try:
        result = coll.insert_many(docs)
        logging.info("Inserted %d documents into %s.%s", len(result.inserted_ids), db_name, collection_name)
    except Exception as e:
        logging.error("Error inserting into MongoDB: %s", e)
    finally:
        client.close()

if __name__ == "__main__":
    import src.transform as transform
    import src.extract as extract
    import logging
    logging.basicConfig(level=logging.INFO)

    raw = extract.fetch_crypto()
    df = transform.transform_crypto(raw)
    load_to_mongo(df)
