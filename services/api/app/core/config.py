"""App settings, read from environment variables or a local .env file.

Keeping settings in one typed class means a missing or wrong value fails
loudly at startup instead of halfway through a request.
"""

from functools import lru_cache

from pydantic import model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

DEV_JWT_SECRET = "dev-only-secret-change-me-before-deploying"  # 32+ bytes, like a real key


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    app_name: str = "Landed API"
    environment: str = "local"
    database_url: str = "postgresql+psycopg://landed:change-me@localhost:5432/landed"

    # Login tokens (JWT). The secret signs tokens: anyone who knows it can
    # create a valid login for any user, so production must set its own.
    jwt_secret_key: str = DEV_JWT_SECRET
    jwt_algorithm: str = "HS256"
    access_token_expire_minutes: int = 60

    @model_validator(mode="after")
    def require_real_secret_outside_local(self) -> "Settings":
        if self.environment in {"local", "test"}:
            return self
        if self.jwt_secret_key == DEV_JWT_SECRET:
            raise ValueError("JWT_SECRET_KEY must be set outside local development")
        if len(self.jwt_secret_key.encode()) < 32:
            # HS256 needs a key of at least 32 bytes (RFC 7518) to be hard to guess.
            raise ValueError("JWT_SECRET_KEY must be at least 32 bytes")
        return self


@lru_cache
def get_settings() -> Settings:
    """Build the settings once and reuse them (lru_cache is a tiny hash-map cache)."""
    return Settings()
