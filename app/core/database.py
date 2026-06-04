from motor.motor_asyncio import AsyncIOMotorClient
from beanie import init_beanie

from app.core.config import settings

from app.models.user import User
from app.models.favorite import Favorite
from app.models.activity import Activity
from app.models.api_log import ApiLog


client = AsyncIOMotorClient(
    settings.MONGO_URI
)

database = client[
    settings.DATABASE_NAME
]

# print(type(client))
# print(type(database))
async def init_db():
    try:
        print("Before init_beanie")

        await init_beanie(
            database=database,
            document_models=[User, Favorite, Activity, ApiLog] # Add all your document models here
        )

        print("After init_beanie")

    except Exception as e:
        import traceback
        traceback.print_exc()
        print(f"ERROR: {e}")