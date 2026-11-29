import os
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI")
DB_NAME = os.getenv("DB_NAME")

client = MongoClient(MONGO_URI)
db = client[DB_NAME]

users = db["users"]
salons = db["salons"]
services = db["services"]
stylists = db["stylists"]
appointments = db["appointments"]
users.create_index("email", unique=True)