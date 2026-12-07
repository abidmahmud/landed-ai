"""Integration tests: talk to a real PostgreSQL. They run in CI, where a
database is started for them, and are skipped elsewhere unless you set
RUN_INTEGRATION_TESTS=1 with a database running (docker compose up -d)."""

import os

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import text

from app.db.session import SessionLocal

pytestmark = [
    pytest.mark.integration,
    pytest.mark.skipif(
        os.getenv("RUN_INTEGRATION_TESTS") != "1",
        reason="set RUN_INTEGRATION_TESTS=1 with a running database",
    ),
]


def test_readiness_with_real_database(client: TestClient) -> None:
    response = client.get("/health/ready")
    assert response.status_code == 200
    assert response.json()["database"] == "up"


def test_pgvector_extension_is_installed_by_migrations() -> None:
    with SessionLocal() as session:
        version = session.execute(
            text("SELECT extversion FROM pg_extension WHERE extname = 'vector'")
        ).scalar_one_or_none()
    assert version is not None, "run `uv run alembic upgrade head` first"
