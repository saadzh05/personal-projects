import json
import redis
import sys
from pymongo import MongoClient

# Connect to Redis
try:
    r = redis.Redis(host='localhost', port=6379, decode_responses=True)
    r.ping()
    sub = r.pubsub()
    sub.subscribe("wind_stream")
except redis.exceptions.ConnectionError:
    print("CRITICAL: Redis is not running! Please start it with 'redis-server'.")
    sys.exit(1)

# Connect to MongoDB
try:
    mongo = MongoClient("mongodb://localhost:27017/", serverSelectionTimeoutMS=2000)
    mongo.server_info() # trigger connection check
    db = mongo["wind_farm"]
    collection = db["turbine_data"]
except Exception as e:
    print(f"CRITICAL: MongoDB is not running! Error: {e}")
    sys.exit(1)

print("Redis → MongoDB storage started...")

try:
    for message in sub.listen():
        if message["type"] == "message":
            data = json.loads(message["data"])
            collection.insert_one(data)
            print("STORED IN MONGO:", data)
except KeyboardInterrupt:
    print("\nStopping Redis → MongoDB storage...")
