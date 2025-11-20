from pymongo import MongoClient
from dotenv import load_dotenv
import os
    
load_dotenv()

# Connect to mongoDB
mongo_uri = os.getenv("MONGO_URI")


# Connect to MongoDB server
client = MongoClient(mongo_uri)

# Set database 
db = client["mydatabase"]

def dbconnect():
    return db