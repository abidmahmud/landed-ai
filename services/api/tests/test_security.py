import uuid
from datetime import timedelta

import jwt
import pytest

from app.core.config import Settings
from app.core.security import (
    create_access_token,
    decode_access_token,
    hash_password,
    verify_password,
)


def test_hash_is_not_the_password_and_verifies() -> None:
    hashed = hash_password("correct horse battery")
    assert hashed != "correct horse battery"
    assert verify_password("correct horse battery", hashed)
    assert not verify_password("wrong password", hashed)


def test_same_password_gets_different_hashes_because_of_the_salt() -> None:
    assert hash_password("same-password") != hash_password("same-password")


def test_token_round_trip() -> None:
    user_id = uuid.uuid4()
    assert decode_access_token(create_access_token(user_id)) == user_id


def test_expired_token_is_rejected() -> None:
    token = create_access_token(uuid.uuid4(), expires_in=timedelta(seconds=-1))
    assert decode_access_token(token) is None


def test_token_signed_with_another_secret_is_rejected() -> None:
    forged = jwt.encode(
        {"sub": str(uuid.uuid4())}, "attacker-secret-that-is-long-enough-1234", algorithm="HS256"
    )
    assert decode_access_token(forged) is None


def test_garbage_token_is_rejected() -> None:
    assert decode_access_token("not-a-token") is None


def test_production_refuses_the_development_secret() -> None:
    with pytest.raises(ValueError, match="JWT_SECRET_KEY"):
        Settings(environment="production")
    with pytest.raises(ValueError, match="32 bytes"):
        Settings(environment="production", jwt_secret_key="too-short")
    Settings(environment="production", jwt_secret_key="x" * 32)
