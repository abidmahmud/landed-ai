"""The sign-up and login flow against real PostgreSQL (runs in CI)."""

import os
import uuid

import pytest
from fastapi.testclient import TestClient

pytestmark = [
    pytest.mark.integration,
    pytest.mark.skipif(
        os.getenv("RUN_INTEGRATION_TESTS") != "1",
        reason="set RUN_INTEGRATION_TESTS=1 with a running database",
    ),
]


def test_register_login_and_profile(client: TestClient) -> None:
    email = f"ci-{uuid.uuid4().hex[:12]}@example.com"
    password = "integration-password"

    registered = client.post("/auth/register", json={"email": email, "password": password})
    assert registered.status_code == 201

    duplicate = client.post("/auth/register", json={"email": email, "password": password})
    assert duplicate.status_code == 409

    token = client.post("/auth/login", data={"username": email, "password": password}).json()[
        "access_token"
    ]
    me = client.get("/users/me", headers={"Authorization": f"Bearer {token}"})
    assert me.status_code == 200
    assert me.json()["email"] == email
