from datetime import datetime

from starlette.middleware.base import (
    BaseHTTPMiddleware
)

from app.models.api_log import ApiLog


class ApiLoggingMiddleware(
    BaseHTTPMiddleware
):

    async def dispatch(
        self,
        request,
        call_next
    ):

        response = await call_next(
            request
        )

        log = ApiLog(
            endpoint=request.url.path,
            method=request.method,
            status_code=response.status_code,
            created_at=datetime.utcnow()
        )

        await log.insert()

        return response