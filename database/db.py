import pymongo
from config import MONGO_URI, DB_NAME

client = pymongo.MongoClient(MONGO_URI)
db = client[DB_NAME]

user_collection = db["users"]
weekly_goals_collection = db["weekly_goals"]



