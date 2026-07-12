# Backend Boilerplate

## Setup (each teammate, once)

```bash
cd backend
python -m venv venv
source venv/bin/activate       # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env           # then fill in DATABASE_URL from the shared Neon project
```

## Run

```bash
uvicorn app.main:app --reload
```

Visit `http://localhost:8000` -> should return `{"status": "ok"}`.
Visit `http://localhost:8000/docs` -> auto-generated API docs, useful for testing routes without a frontend.

## Where things go

- `app/models/` — SQLModel table definitions (one file per table, roughly)
- `app/routers/` — route files, included in `main.py`
- `app/core/config.py` — env vars
- `app/core/database.py` — DB engine + session, don't touch unless you know why

## Auth split

- `app/routers/auth.py` has both teammates' routes for now — merge carefully,
  or split into two files once it grows.
- `User` model in `app/models/user.py` already has `hashed_password` (nullable)
  and `auth_provider` fields so both auth flows share one table.
