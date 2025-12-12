import motor.motor_asyncio
from .config import settings

# MongoDB client
client = motor.motor_asyncio.AsyncIOMotorClient(settings.mongodb_url)
database = client[settings.database_name]

# Collection references
users_collection = database.get_collection("users")
