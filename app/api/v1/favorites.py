from fastapi import APIRouter
from fastapi import Depends

from app.schemas.request.favorite import (
    FavoriteCreateRequest
)

from app.schemas.response.base import (
    ApiResponse
)

from app.core.dependencies import (
    get_current_user
)

from app.services.favorite_service import (
    FavoriteService
)

router = APIRouter(
    prefix="/favorites",
    tags=["Favorites"]
)


@router.post(
    "",
    response_model=ApiResponse
)
async def create_favorite(
    payload: FavoriteCreateRequest,
    user=Depends(
        get_current_user
    )
):

    favorite = (
        await FavoriteService.create_favorite(
            user_id=user["sub"],
            item_type=payload.item_type,
            title=payload.title,
            url=payload.url
        )
    )

    return ApiResponse(
        success=True,
        message="Favorite Created",
        data=favorite
    )


@router.get(
    "",
    response_model=ApiResponse
)
async def get_favorites(
    user=Depends(
        get_current_user
    )
):

    favorites = (
        await FavoriteService.list_favorites(
            user["sub"]
        )
    )

    return ApiResponse(
        success=True,
        message="Favorites Retrieved",
        data=favorites
    )