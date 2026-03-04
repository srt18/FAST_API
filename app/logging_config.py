import logging

from app.config import get_settings
from app.app_log import configure_file_logging


def configure_logging() -> None:
    """Configure application-wide logging (console + file)."""

    settings = get_settings()

    log_level = logging.DEBUG if settings.debug else logging.INFO

    logging.basicConfig(
        level=log_level,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    )

    # Also write logs to `app/app.log`
    configure_file_logging(log_level)