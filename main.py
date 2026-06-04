from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.core.config import settings
from app.core.database import init_db
from app.core.exceptions import global_exception_handler

from app.api.v1.auth import router as auth_router
from app.api.v1.users import router as user_router
from app.api.v1.dogs import router as dog_router
from app.api.v1.foxes import router as fox_router
from app.api.v1.avatars import router as avatar_router
from app.api.v1.artworks import router as artwork_router
from app.api.v1.holidays import router as holiday_router
from app.api.v1.analytics import router as analytics_router
from app.api.v1.favorites import router as favorite_router

from app.middleware.api_logging import (
    ApiLoggingMiddleware
)

@asynccontextmanager
async def lifespan(app: FastAPI):

    await init_db()

    yield


app = FastAPI(
    title="FastAPI Media Hub",
    description="""
A production-ready FastAPI application integrating multiple public APIs.

## Features

- JWT Authentication
- MongoDB
- Beanie ODM
- External API Integration
- Favorites Management
- Analytics
- Activity Tracking
- OpenAPI Documentation

## APIs

- Dogs
- Foxes
- Avatars
- Artworks
- Holidays
""",
    version="1.0.0",
    contact={
        "name": "Your Name",
        "email": "yourmail@gmail.com"
    },
    license_info={
        "name": "MIT"
    },
    lifespan=lifespan,
    terms_of_service="https://example.com/terms/"
)

app.add_exception_handler(
    Exception,
    global_exception_handler
)
app.add_middleware(
    ApiLoggingMiddleware
)

app.include_router(auth_router, prefix="/api/v1")
app.include_router(user_router, prefix="/api/v1")
app.include_router(dog_router, prefix="/api/v1")
app.include_router(fox_router, prefix="/api/v1")
app.include_router(avatar_router, prefix="/api/v1")
app.include_router(artwork_router, prefix="/api/v1")
app.include_router(holiday_router, prefix="/api/v1")
app.include_router(analytics_router, prefix="/api/v1")
app.include_router(favorite_router, prefix="/api/v1")