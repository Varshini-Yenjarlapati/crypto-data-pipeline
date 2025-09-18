# Crypto Data Pipeline 

A Python ETL pipeline that fetches real-time cryptocurrency data from CoinGecko, transforms it, loads it into MongoDB, and visualizes price trends.

## Features

* **Extract**: Pulls live data for Bitcoin, Ethereum, Cardano (default) from CoinGecko API.
* **Transform**: Cleans, validates, and standardizes data using Pandas and Pandera.
* **Load**: Inserts processed data into MongoDB with timestamp tracking.
* **Analyze**: Generates a price trend plot for each cryptocurrency.

## Project Structure

```
crypto-data-pipeline/
├── data/               # Output folder (plots, raw/processed ignored in git)
├── logs/               # Logging files
├── src/
│   ├── analyze.py      # Visualization script
│   ├── config.py       # Configuration (API URLs, DB info)
│   ├── extract.py      # Fetch data from API
│   ├── transform.py    # Clean & validate data
│   ├── load.py         # Insert data into MongoDB
│   └── utils/db.py     # MongoDB helper
├── .gitignore
├── requirements.txt
└── README.md
```

## Getting Started

### Prerequisites

* Python 3.10+
* MongoDB Atlas or local MongoDB
* Pipenv or virtualenv recommended

### Install Dependencies

```bash
python -m venv venv
venv\Scripts\activate      # Windows
source venv/bin/activate   # macOS/Linux
pip install -r requirements.txt
```

### Configuration

Create a `.env` file with:

```
MONGO_URI=<your-mongodb-uri>
DB_NAME=crypto_db
COLLECTION_NAME=prices
```

## Running the ETL Pipeline

### Single Run (Test)

```bash
python -m src.pipeline --once
```

### Continuous Run (every 60 seconds)

```bash
python -m src.pipeline
```

### Custom Interval & Coins

```bash
python -m src.pipeline --interval 30 --ids bitcoin,ethereum --vs usd
```

## Analyzing Data

```bash
python -m src.analyze
```

Generates a plot `data/crypto_prices.png` showing price trends.

## Logs

Logs are stored in `logs/` (ignored in Git). Includes timestamps for fetch, transform, and load operations.

## Contributing

Open to improvements, additional coins, or advanced visualizations!


