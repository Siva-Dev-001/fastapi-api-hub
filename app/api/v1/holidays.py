import httpx

from fastapi import APIRouter

router = APIRouter(
    prefix="/holidays",
    tags=["Holidays"]
)


@router.get("/{country_code}")
async def holidays(
    country_code: str
):

    async with httpx.AsyncClient() as client:

        response = await client.get(
            f"https://date.nager.at/api/v3/PublicHolidays/2026/{country_code}"
        )

    return {
        "success": True,
        "message": "Holiday list",
        "data": response.json()
    }