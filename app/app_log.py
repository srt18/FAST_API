import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path


# Log file will be created next to this module as "app.log"
_LOG_FILE_PATH = Path(__file__).with_suffix(".log")


def configure_file_logging(level: int) -> None:
    """Attach a rotating file handler to the root logger.

    This is called from `app.logging_config.configure_logging` so that all
    application logs are also written to `app.app_log.log`.
    """

    root_logger = logging.getLogger()
    root_logger.setLevel(level)

    # Avoid adding the same handler multiple times (e.g. during reload)
    for handler in root_logger.handlers:
        if isinstance(handler, RotatingFileHandler) and getattr(
            handler, "baseFilename", None
        ) == str(_LOG_FILE_PATH):
            return

    file_handler = RotatingFileHandler(
        _LOG_FILE_PATH,
        maxBytes=1_000_000,  # ~1MB per file
        backupCount=3,
        encoding="utf-8",
    )
    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
    )
    file_handler.setFormatter(formatter)

    root_logger.addHandler(file_handler)
