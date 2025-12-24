# Materials API

Small FastAPI application serving a materials dataset using SQLAlchemy + SQLite.

## Features
- FastAPI (Python 3.12)
- SQLAlchemy 2.x ORM
- Pydantic v2 schemas
- Alembic migrations
- Idempotent CSV seeding on startup
- Tests with pytest and coverage
- CI with GitHub Actions (lint, format checks, tests, security scans)

## Quickstart

1. Create a virtual environment (Windows PowerShell):

```powershell
python -m venv .venv; .\.venv\Scripts\Activate.ps1
```

2. Install requirements:

```powershell
pip install -r requirements.txt
```

3. Copy example env and start:

```powershell
copy .env.example .env
uvicorn src.app.main:app --host 0.0.0.0 --port 8000
```

The application will run alembic migrations (if used) and seed data from `data/materials_seed.csv` on startup if the table is empty.

## API Endpoints

- `GET /api/v1/materials` — list materials (params: `limit`, `offset`, `region`, `sort_by`)
- `GET /api/v1/materials/{material_number}` — fetch material by id
- `GET /api/v1/materials/by-region/{region}` — list materials for region

### Example

```powershell
curl http://localhost:8000/api/v1/materials
```

## Testing

Run pytest with coverage:

```powershell
pytest --cov=src/app
```

## Linting & Security

- `black --check` and `isort --check-only`
- `pylint src tests` (aim for >= 9.5)
- `bandit -r src` and `pip-audit -r requirements.txt`

## Architecture

```mermaid
flowchart LR
  API[FastAPI API layer] --> Services[Service layer]
  Services --> ORM[SQLAlchemy ORM]
  ORM --> DB[SQLite Database]
  subgraph CI
    Lint(Linting & Format)
    Tests(Test suite)
    Security(Bandit & Pip-audit)
  end
  API -->|startup seed| Seed[CSV Seed]
  Seed --> DB
```
