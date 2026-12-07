"""Sign-up and login, end to end through the API (with an in-memory database)."""

import uuid
from datetime import timedelta

from fastapi.testclient import TestClient

from app.core.security import create_access_token

EMAIL = "priya@example.com"
PASSWORD = "a-strong-password"


def register(api: TestClient, email: str = EMAIL, password: str = PASSWORD) -> dict[str, str]:
    response = api.post("/auth/register", json={"email": email, "password": password})
    assert response.status_code == 201, response.text
    body: dict[str, str] = response.json()
    return body


def login(api: TestClient, email: str = EMAIL, password: str = PASSWORD) -> str:
    response = api.post("/auth/login", data={"username": email, "password": password})
    assert response.status_code == 200, response.text
    token: str = response.json()["access_token"]
    return token


def test_register_returns_the_user_without_the_password(api: TestClient) -> None:
    user = register(api, email="Priya@Example.com")
    assert user["email"] == "priya@example.com"
    assert "password" not in user and "password_hash" not in user
    assert uuid.UUID(user["id"])


def test_register_rejects_a_duplicate_email_in_any_case(api: TestClient) -> None:
    register(api)
    response = api.post("/auth/register", json={"email": EMAIL.upper(), "password": PASSWORD})
    assert response.status_code == 409


def test_register_validates_input(api: TestClient) -> None:
    short = api.post("/auth/register", json={"email": EMAIL, "password": "short"})
    bad_email = api.post("/auth/register", json={"email": "not-an-email", "password": PASSWORD})
    assert short.status_code == 422
    assert bad_email.status_code == 422


def test_login_then_read_my_profile(api: TestClient) -> None:
    user = register(api)
    token = login(api)
    response = api.get("/users/me", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 200
    assert response.json()["id"] == user["id"]


def test_wrong_password_and_unknown_email_get_the_same_answer(api: TestClient) -> None:
    register(api)
    wrong_password = api.post("/auth/login", data={"username": EMAIL, "password": "wrong-pass"})
    unknown_email = api.post(
        "/auth/login", data={"username": "nobody@example.com", "password": PASSWORD}
    )
    assert wrong_password.status_code == unknown_email.status_code == 401
    assert wrong_password.json() == unknown_email.json()


def test_profile_needs_a_token(api: TestClient) -> None:
    assert api.get("/users/me").status_code == 401


def test_profile_rejects_bad_tokens(api: TestClient) -> None:
    user = register(api)
    expired = create_access_token(uuid.UUID(user["id"]), expires_in=timedelta(seconds=-1))
    for_missing_user = create_access_token(uuid.uuid4())
    for token in ["garbage", expired, for_missing_user]:
        response = api.get("/users/me", headers={"Authorization": f"Bearer {token}"})
        assert response.status_code == 401
