import httpx


class ExternalAPIService:

    @staticmethod
    async def get(url: str):

        async with httpx.AsyncClient() as client:

            response = await client.get(
                url,
                timeout=30
            )

            response.raise_for_status()

            return response.json()