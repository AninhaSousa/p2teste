from motor.motor_asyncio import AsyncIOMotorClient
from bson import ObjectId
import os

MONGO_URL = os.getenv("MONGO_URL", "mongodb://mongo:27017/")
client = AsyncIOMotorClient(MONGO_URL)

db = client["transflow"]
collection = db["corridas"]

async def insert_corrida(corrida):
    result = await collection.insert_one(corrida.model_dump())
    return str(result.inserted_id)

async def get_all_corridas():
    corridas = await collection.find().to_list(1000)
    for c in corridas:
        c["_id"] = str(c["_id"])
    return corridas

async def get_corridas_by_pagamento(forma):
    corridas = await collection.find({"forma_pagamento": forma}).to_list(1000)
    for c in corridas:
        c["_id"] = str(c["_id"])
    return corridas
