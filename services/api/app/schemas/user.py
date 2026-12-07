"""Request and response shapes for users and login.

Schemas are separate from database models on purpose: the API never sends
`password_hash` back, and never accepts an `id` from the client.
"""

import uuid
from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class UserCreate(BaseModel):
    email: EmailStr
    # 8 is the minimum length NIST recommends; the maximum stops someone
    # sending a huge string to make hashing slow.
    password: str = Field(min_length=8, max_length=128)


class UserRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    email: EmailStr
    created_at: datetime


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"
