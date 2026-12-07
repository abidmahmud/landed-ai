"""Health checks.

Cloud platforms call these endpoints every few seconds:
- /health answers "is the process alive?" If not, the container is restarted.
- /health/ready answers "can it serve requests?" If the database is down,
  traffic is sent elsewhere until it recovers.
"""

from typing import Annotated

from fastapi import APIRouter, Depends, Response, status
from pydantic import BaseModel
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from app.db.session import get_db

router = APIRouter(tags=["health"])


class HealthStatus(BaseModel):
    status: str
    database: str | None = None


@router.get("/health")
def liveness() -> HealthStatus:
    return HealthStatus(status="ok")


@router.get(
    "/health/ready",
    responses={503: {"model": HealthStatus, "description": "Database unreachable"}},
)
def readiness(response: Response, db: Annotated[Session, Depends(get_db)]) -> HealthStatus:
    try:
        db.execute(text("SELECT 1"))
    except SQLAlchemyError:
        response.status_code = status.HTTP_503_SERVICE_UNAVAILABLE
        return HealthStatus(status="unavailable", database="down")
    return HealthStatus(status="ok", database="up")
