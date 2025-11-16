from motor.motor_asyncio import AsyncIOMotorClient
from fastapi import Depends
import os

MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017")
client = AsyncIOMotorClient(MONGO_URI)

db = client["test"]
collection = db["documentos"]

# Criar o índice via linha de comando no mongo
# db.documentos.createIndex({ titulo: "text", conteudo: "text" })

# Criar o índice pelo python
# collection.create_index([
#     ("titulo", "text"),
#     ("autor", "text"),
#     ("conteudo", "text")
# ])
