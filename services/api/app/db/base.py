"""Base class for all database tables (SQLAlchemy models)."""

from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    pass
