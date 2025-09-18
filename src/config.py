import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Database config
MONGO_URI = os.getenv("MONGO_URI")
DB_NAME = os.getenv("DB_NAME", "crypto_db")
COLLECTION_NAME = os.getenv("COLLECTION_NAME", "prices")

# API config
API_URL = "https://api.coingecko.com/api/v3/simple/price"
DEFAULT_IDS = "bitcoin,ethereum,cardano"
DEFAULT_VS_CURRENCY = "usd"