from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.database import create_db_and_tables
from app.core.config import settings

# Importing models here ensures SQLModel knows about them before
# create_db_and_tables() runs. Add new model files' imports here too.
from app.models import user  # noqa: F401

from app.routers import auth

app = FastAPI(title="Hackathon Backend")

# Allows your Next.js frontend (running on localhost:3000) to call this API.
app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.FRONTEND_URL],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)


@app.on_event("startup")
def on_startup():
    create_db_and_tables()


@app.get("/")
def health_check():
    return {"status": "ok"}
