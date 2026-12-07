"""App settings, read from environment variables or a local .env file.

Keeping settings in one typed class means a missing or wrong value fails
loudly at startup instead of halfway through a request.
"""

from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    app_name: str = "Landed API"
    environment: str = "local"
    database_url: str = "postgresql+psycopg://landed:change-me@localhost:5432/landed"


@lru_cache
def get_settings() -> Settings:
    """Build the settings once and reuse them (lru_cache is a tiny hash-map cache)."""
    return Settings()
