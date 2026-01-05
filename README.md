# FastAPI + SQLModel

Minimal FastAPI application with SQLModel and PostgreSQL.

## Prerequisites

- Python 3.13+
- PostgreSQL database

## Installation

```bash
uv sync
```

## Configuration

Update database URL in [`db/session.py`](db/session.py:3):
```python
DB_URL = "postgresql+psycopg2://user:password@localhost:port/dbname"
```

## Run

```bash
uv run python -m uvicorn main:app --reload
```

API: http://localhost:8000  
Docs: http://localhost:8000/docs

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST   | `/items/` | Create item |
| GET    | `/items/` | List all items |
| GET    | `/items/{id}` | Get item by ID |
| PUT    | `/items/{id}` | Update item |
| DELETE | `/items/{id}` | Delete item |

## Project Structure

```
my-fastapi-sqlmodel/
├── db/
│   └── session.py      # Database connection
├── models/
│   └── item.py         # SQLModel schemas
├── routers/
│   └── item.py         # API routes
├── services/
│   └── item.py         # Business logic
└── main.py             # FastAPI app
```
