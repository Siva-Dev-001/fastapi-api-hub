import sys
from loguru import logger

logger.remove()

logger.add(
    sys.stdout,
    level="INFO",
    enqueue=True
)

logger.add(
    "logs/app.log",
    rotation="10 MB",
    retention="30 days",
    level="INFO"
)