import os
from pathlib import Path

from dotenv import load_dotenv
from pymongo import MongoClient


BASE_DIR = Path(__file__).resolve().parents[2]
ENV_PATH = BASE_DIR / ".env"

load_dotenv(ENV_PATH)


MONGO_URI = os.getenv("MONGO_URI")
DB_NAME = os.getenv("DB_NAME")


if not MONGO_URI:
    raise ValueError("Falta la variable MONGO_URI en el archivo .env")

if not DB_NAME:
    raise ValueError("Falta la variable DB_NAME en el archivo .env")


class MongoDatabase:
    def __init__(self):
        self.client = MongoClient(MONGO_URI)
        self.db = self.client[DB_NAME]

    def get_collection(self, collection_name: str):
        return self.db[collection_name]


database = MongoDatabase()
