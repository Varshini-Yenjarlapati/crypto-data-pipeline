import pandas as pd
import pandera.pandas as pa
from pandera.pandas import Column, DataFrameSchema, Check
import logging

# Define schema
crypto_schema = DataFrameSchema({
    "id": Column(str, nullable=False),
    "symbol": Column(str, nullable=False),
    "current_price": Column(float, Check.ge(0), nullable=False),
    "market_cap": Column(float, Check.ge(0), nullable=True),
    "last_updated": Column(pa.DateTime, nullable=False)
})

def transform_crypto(raw_json):
    if not raw_json:
        logging.warning("No data to transform.")
        return pd.DataFrame(columns=["id","symbol","current_price","market_cap","last_updated"])
    
    # Convert list of dicts to DataFrame
    df = pd.DataFrame(raw_json)
    df = df[["id","symbol","current_price","market_cap","last_updated"]].copy()
    df["last_updated"] = pd.to_datetime(df["last_updated"], errors="coerce", utc=True)

    # Validate with Pandera
    try:
        df_valid = crypto_schema.validate(df, lazy=True)
    except pa.errors.SchemaErrors as e:
        logging.error("Validation errors:\n%s", e.failure_cases)
        df_valid = df.dropna(subset=["id","current_price","last_updated"]).copy()

    logging.info("Transformed and validated dataframe with %d rows", len(df_valid))
    return df_valid
