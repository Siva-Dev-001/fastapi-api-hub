from datetime import datetime, timezone as UTC
from typing import Optional

from beanie import Document, Indexed
from pydantic import EmailStr, Field


class User(Document):
    full_name: str
    email: Indexed(EmailStr, unique=True)
    hashed_password: str
    is_active: bool = True
    role: str = "user"
    created_at: datetime = Field(default_factory=lambda: datetime.now(UTC))
    updated_at: Optional[datetime] = None

    class Settings:
        name = "users"