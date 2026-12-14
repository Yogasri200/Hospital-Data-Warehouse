from pymongo import MongoClient

MONGO_URI = "mongodb://localhost:27017/"
DATABASE_NAME = "hospital"

client = MongoClient(MONGO_URI)

db = client[DATABASE_NAME]

patients_collection = db["patients"]
doctors_collection = db["doctors"]
appointments_collection = db["appointments"]
treatments_collection = db["treatments"]

print("✅ MongoDB connected successfully!")
print(f"📊 Database: {DATABASE_NAME}")