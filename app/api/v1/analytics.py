from fastapi import APIRouter
from app.schemas.response.base import (
    ApiResponse
)

from app.services.analytics_service import (
    AnalyticsService
)

router = APIRouter(
    prefix="/analytics",
    tags=["Analytics"]
)


@router.get("/usage")
async def usage_stats():

    return {
        "success": True,
        "message": "Usage Stats"
    }


@router.get("/top-category")
async def top_category():

    return {
        "success": True,
        "message": "Top Category"
    }


@router.get("/user-stats")
async def user_stats():

    return {
        "success": True,
        "message": "User Statistics"
    }

@router.get(
    "/dashboard",
    response_model=ApiResponse
)
async def dashboard():

    data = await AnalyticsService.dashboard()

    return ApiResponse(
        success=True,
        message="Dashboard Statistics",
        data=data
    )