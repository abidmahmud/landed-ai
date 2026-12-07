"""The users table."""

import uuid
from datetime import datetime

from sqlalchemy import DateTime, String, func
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base


class User(Base):
    __tablename__ = "users"

    # A random UUID instead of 1, 2, 3...: ids can't be guessed, and they can
    # be created anywhere without asking the database for the next number.
    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    # unique=True creates a B-tree index, so finding a user by email at login
    # is a fast lookup instead of a scan through every row.
    email: Mapped[str] = mapped_column(String(320), unique=True, index=True)
    # Only the hash is stored, never the password itself.
    password_hash: Mapped[str] = mapped_column(String(255))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
