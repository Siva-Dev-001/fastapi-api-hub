from app.models.activity import Activity

from app.repositories.activity_repository import (
    ActivityRepository
)


class ActivityService:

    @staticmethod
    async def log_activity(
        user_id: str,
        action: str,
        metadata: dict = None
    ):

        activity = Activity(
            user_id=user_id,
            action=action,
            metadata=metadata or {}
        )

        await ActivityRepository.log(
            activity
        )