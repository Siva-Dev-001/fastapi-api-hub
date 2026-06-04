from app.models.favorite import Favorite


class FavoriteRepository:

    @staticmethod
    async def create(
        favorite: Favorite
    ):

        await favorite.insert()

        return favorite

    @staticmethod
    async def get_user_favorites(
        user_id: str
    ):

        return await Favorite.find(
            Favorite.user_id == user_id
        ).to_list()
    
    @staticmethod
    async def delete(
        favorite_id: str
    ):

        favorite = await Favorite.get(
            favorite_id
        )

        if favorite:
            await favorite.delete()

        return favorite

    @staticmethod
    async def count_all():

        return await Favorite.count()