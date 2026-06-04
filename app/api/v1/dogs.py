from fastapi import APIRouter

from app.services.dog_service import (
    DogService
)

from app.schemas.response.base import (
    ApiResponse
)

router = APIRouter(
    prefix="/dogs",
    tags=["Dogs"]
)


@router.get(
    "/random",
    response_model=ApiResponse
)
async def random_dog():

    data = await DogService.random_dog()

    return ApiResponse(
        success=True,
        message="Dog Retrieved",
        data=data
    )