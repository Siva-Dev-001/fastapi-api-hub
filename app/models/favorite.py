from datetime import datetime

from beanie import Document
from pydantic import Field


class Favorite(Document):

    user_id: str

    item_type: str

    title: str

    url: str

    created_at: datetime = Field(
        default_factory=datetime.utcnow
    )

    class Settings:
        name = "favorites"