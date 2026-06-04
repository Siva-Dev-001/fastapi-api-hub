from app.services.external_api_service import (
    ExternalAPIService
)


class DogService:

    @staticmethod
    async def random_dog():

        return await ExternalAPIService.get(
            "https://dog.ceo/api/breeds/image/random"
        )