"""Import every model here so Alembic sees all tables."""

from app.models.user import User

__all__ = ["User"]
