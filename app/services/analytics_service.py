from app.repositories.favorite_repository import (
    FavoriteRepository
)

from app.repositories.activity_repository import (
    ActivityRepository
)

from app.repositories.api_log_repository import (
    ApiLogRepository
)


class AnalyticsService:

    @staticmethod
    async def dashboard():

        return {
            "total_favorites":
                await FavoriteRepository.count_all(),

            "total_activities":
                await ActivityRepository.count_all(),

            "total_api_calls":
                await ApiLogRepository.count_all()
        }