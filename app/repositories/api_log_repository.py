from app.models.api_log import ApiLog


class ApiLogRepository:

    @staticmethod
    async def create(log: ApiLog):

        await log.insert()

        return log

    @staticmethod
    async def count_all():

        return await ApiLog.count()