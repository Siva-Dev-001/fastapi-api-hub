from app.models.favorite import Favorite

from app.repositories.favorite_repository import (
    FavoriteRepository
)

from app.services.activity_service import (
    ActivityService
)


class FavoriteService:

    @staticmethod
    async def create_favorite(
        user_id: str,
        item_type: str,
        title: str,
        url: str
    ):

        favorite = Favorite(
            user_id=user_id,
            item_type=item_type,
            title=title,
            url=url
        )

        await FavoriteRepository.create(
            favorite
        )

        await ActivityService.log_activity(
            user_id,
            "favorite_created",
            {
                "title": title,
                "type": item_type
            }
        )

        return favorite

    @staticmethod
    async def list_favorites(
        user_id: str
    ):

        return await FavoriteRepository.get_user_favorites(
            user_id
        )