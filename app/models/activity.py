from datetime import datetime

from beanie import Document
from pydantic import Field


class Activity(Document):
    user_id: str
    action: str

    metadata: dict = Field(default_factory=dict)

    created_at: datetime = Field(
        default_factory=datetime.utcnow
    )

    class Settings:
        name = "activities"