from fastapi import APIRouter
from fastapi import Depends

from app.core.dependencies import (
    get_current_user
)

from app.schemas.response.base import (
    ApiResponse
)

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)


@router.get(
    "/me",
    response_model=ApiResponse,
    summary="Current User"
)
async def current_user(
    user=Depends(
        get_current_user
    )
):

    return ApiResponse(
        success=True,
        message="Profile Retrieved",
        data=user
    )