# backend/database.py
import os
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

MONGO_URL = os.getenv("MONGO_URL", "mongodb://127.0.0.1:27017")
DB_NAME   = os.getenv("MONGO_DB",  "smartpack_ai")

client = MongoClient(MONGO_URL)
db = client[DB_NAME]
packaging_collection = db["packaging_data"]

