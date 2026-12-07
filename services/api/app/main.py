"""Entry point: builds the FastAPI app and plugs in each group of routes.

Run locally with:  uv run uvicorn app.main:app --reload
Then open http://localhost:8000/docs for interactive API docs.
"""

from fastapi import FastAPI

from app.api.routes import auth, health
from app.core.config import get_settings


def create_app() -> FastAPI:
    settings = get_settings()
    app = FastAPI(
        title=settings.app_name,
        version="0.1.0",
        description="Backend for Landed: job matching and visa answers for international talent.",
    )
    app.include_router(health.router)
    app.include_router(auth.router)
    return app


app = create_app()
