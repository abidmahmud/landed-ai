"""Password hashing and login tokens.

Hashing: a password is turned into a one-way fingerprint with Argon2, a
deliberately slow algorithm with a random salt, so a leaked database does
not reveal passwords and identical passwords get different hashes.

Tokens: after login the user gets a JWT, a signed message that says "this is
user X until time T". The server checks the signature on each request
instead of looking up a session, so any server instance can verify it.
"""

import uuid
from datetime import UTC, datetime, timedelta

import jwt
from pwdlib import PasswordHash

from app.core.config import get_settings

password_hasher = PasswordHash.recommended()

# Used when a login email doesn't exist, so a wrong email takes as long as a
# wrong password. Otherwise response times would reveal which emails exist.
DUMMY_HASH = password_hasher.hash("dummy-password-for-timing")


def hash_password(password: str) -> str:
    return password_hasher.hash(password)


def verify_password(password: str, password_hash: str) -> bool:
    return password_hasher.verify(password, password_hash)


def create_access_token(user_id: uuid.UUID, expires_in: timedelta | None = None) -> str:
    settings = get_settings()
    now = datetime.now(UTC)
    expires = now + (expires_in or timedelta(minutes=settings.access_token_expire_minutes))
    payload = {"sub": str(user_id), "iat": now, "exp": expires}
    return jwt.encode(payload, settings.jwt_secret_key, algorithm=settings.jwt_algorithm)


def decode_access_token(token: str) -> uuid.UUID | None:
    """Return the user id inside a valid token, or None if the token is
    expired, tampered with, or malformed."""
    settings = get_settings()
    try:
        payload = jwt.decode(token, settings.jwt_secret_key, algorithms=[settings.jwt_algorithm])
        return uuid.UUID(payload["sub"])
    except (jwt.PyJWTError, KeyError, ValueError):
        return None
