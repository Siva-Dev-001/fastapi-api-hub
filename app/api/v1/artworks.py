import random
import httpx

from fastapi import APIRouter

router = APIRouter(
    prefix="/artworks",
    tags=["Artworks"]
)


@router.get("/random")
async def random_artwork():

    object_id = random.randint(
        1,
        1000
    )

    async with httpx.AsyncClient() as client:

        response = await client.get(
            f"https://collectionapi.metmuseum.org/public/collection/v1/objects/{object_id}"
        )

    return {
        "success": True,
        "message": "Artwork fetched",
        "data": response.json()
    }