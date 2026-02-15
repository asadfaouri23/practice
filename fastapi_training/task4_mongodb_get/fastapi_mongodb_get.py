from fastapi import FastAPI
from motor.motor_asyncio import AsyncIOMotorClient
import uvicorn
app = FastAPI()

# MongoDB Connection
client = AsyncIOMotorClient("mongodb://localhost:27017")

# Database + Collection
db = client["task4"]
collection = db["new"]


@app.get("/users")
async def get_users():
    users = await collection.find({}, {"_id": 0, "name": 1, "role": 1}).to_list(100)
    return users
# Run main
if __name__ == "__main__":
     uvicorn.run(app, host="127.0.0.1", port=8000)