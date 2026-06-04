from app.models.activity import Activity


class ActivityRepository:

    @staticmethod
    async def log(activity: Activity):

        await activity.insert()

        return activity

    @staticmethod
    async def get_user_activities(
        user_id: str
    ):

        return await Activity.find(
            Activity.user_id == user_id
        ).to_list()

    @staticmethod
    async def count_all():

        return await Activity.count()