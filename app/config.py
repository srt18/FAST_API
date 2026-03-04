from functools import lru_cache
# from pydantic import BaseSettings
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    app_name: str = "Address Book API"
    debug: bool = False
    database_url: str = "sqlite:///./address_book.sqlite3"

    class Config:
        env_file = ".eastvantage.env"
        env_file_encoding = "utf-8"


@lru_cache
def get_settings() -> Settings:
    """Return cached application settings."""
    return Settings()

