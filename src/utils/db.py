
from pymongo import MongoClient
import logging
from src.config import MONGO_URI

def get_mongo_client():
    
    if not MONGO_URI:
        raise RuntimeError("MONGO_URI not set. Check your .env and config.py")
    logging.info("Connecting to MongoDB...")
    return MongoClient(MONGO_URI)
