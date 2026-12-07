"""Unit tests: no real database needed. We swap the database session for a
fake one (a technique called dependency override, or mocking)."""

from typing import Any

from fastapi.testclient import TestClient
from sqlalchemy.exc import OperationalError

from app.db.session import get_db
from app.main import app


class FakeSession:
    def __init__(self, fail: bool = False) -> None:
        self.fail = fail

    def execute(self, *args: Any, **kwargs: Any) -> None:
        if self.fail:
            raise OperationalError("SELECT 1", {}, Exception("connection refused"))


def test_liveness(client: TestClient) -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "database": None}


def test_readiness_when_database_is_up(client: TestClient) -> None:
    app.dependency_overrides[get_db] = lambda: FakeSession()
    response = client.get("/health/ready")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "database": "up"}


def test_readiness_when_database_is_down(client: TestClient) -> None:
    app.dependency_overrides[get_db] = lambda: FakeSession(fail=True)
    response = client.get("/health/ready")
    assert response.status_code == 503
    assert response.json() == {"status": "unavailable", "database": "down"}


def test_openapi_docs_are_published(client: TestClient) -> None:
    response = client.get("/openapi.json")
    assert response.status_code == 200
    assert response.json()["info"]["title"] == "Landed API"
