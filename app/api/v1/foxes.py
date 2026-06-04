import httpx

from fastapi import APIRouter

router = APIRouter(
    prefix="/foxes",
    tags=["Foxes"]
)


@router.get(
    "/random"
)
async def random_fox():

    async with httpx.AsyncClient() as client:

        response = await client.get(
            "https://randomfox.ca/floof/"
        )

    return {
        "success": True,
        "message": "Fox fetched",
        "data": response.json()
    }