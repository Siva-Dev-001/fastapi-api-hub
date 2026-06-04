from datetime import datetime

from beanie import Document
from pydantic import Field


class ApiLog(Document):

    endpoint: str

    method: str

    status_code: int

    created_at: datetime = Field(
        default_factory=datetime.utcnow
    )

    class Settings:
        name = "api_logs"