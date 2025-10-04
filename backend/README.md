# GymTracker Backend

Backend service for the GymTracker platform built with FastAPI and SQLModel.

## Getting Started

1. Create and activate a virtual environment.
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows use: .venv\Scripts\activate
   ```
2. Install dependencies.
   ```bash
   pip install -r requirements.txt
   ```
3. Copy `.env.example` to `.env` and adjust values.
4. Apply database migrations.
   ```bash
   alembic upgrade head
   ```
5. Run the development server.
   ```bash
   uvicorn app.main:app --reload
   ```

## Database Migrations

Generate a new migration once models change:
```bash
alembic revision --autogenerate -m "describe change"
```
Apply migrations:
```bash
alembic upgrade head
```
Downgrade if needed:
```bash
alembic downgrade -1
```

## Testing

```bash
pytest
```

## Code Quality

```bash
ruff check .
black --check .
mypy .
```
