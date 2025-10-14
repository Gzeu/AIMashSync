"""Logging configuration for AIMashSync"""

import sys
from loguru import logger as _logger
from .config import settings


# Remove default handler
_logger.remove()

# Add custom handler with format
_logger.add(
    sys.stdout,
    level=settings.log_level.upper(),
    format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | <level>{level: <8}</level> | <cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - <level>{message}</level>",
    colorize=True
)

# Add file handler if not in debug mode
if not settings.debug:
    _logger.add(
        "logs/aimashsync.log",
        rotation="10 MB",
        retention="1 week",
        level="INFO",
        format="{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {name}:{function}:{line} - {message}"
    )

# Export logger
logger = _logger