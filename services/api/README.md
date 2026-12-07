# API service

The main backend, written in Python with [FastAPI](https://fastapi.tiangolo.com/). It will own login, profiles, CVs, saved jobs, and applications, and call the AI and ML services.

**Status:** Phase 1, step 1. The app starts, connects to PostgreSQL, and has health checks, tests, and CI. Login and data endpoints come next.

## Layout

```
app/
  main.py              builds the app and plugs in the routes
  core/config.py       settings from environment variables
  db/session.py        database connection pool and per-request session
  db/base.py           base class for database tables
  api/routes/health.py health check endpoints
migrations/            Alembic database migrations (versioned schema changes)
tests/                 unit tests (no database needed)
tests/integration/     tests against a real PostgreSQL
Dockerfile             production image
```

## Run it locally

You need [uv](https://docs.astral.sh/uv/) (installs Python and packages) and Docker for the database.

```bash
# from the repository root: start PostgreSQL and Redis
cp .env.example .env
docker compose up -d

# then in services/api
cd services/api
uv sync                                  # install exact versions from uv.lock
export DATABASE_URL=postgresql+psycopg://landed:change-me@localhost:5432/landed
uv run alembic upgrade head              # apply database migrations
uv run uvicorn app.main:app --reload     # start the API
```

Open http://localhost:8000/docs for interactive API docs.

## Checks (the same ones CI runs)

```bash
uv run ruff check .           # lint: common bugs and style
uv run ruff format --check .  # formatting
uv run mypy app               # type check
uv run pytest                 # tests (integration tests skip without a database)
RUN_INTEGRATION_TESTS=1 uv run pytest   # include integration tests
```

## Endpoints

| Method | Path | What it does |
| --- | --- | --- |
| GET | `/health` | Liveness: the process is running |
| GET | `/health/ready` | Readiness: the database answers; returns 503 if not |
