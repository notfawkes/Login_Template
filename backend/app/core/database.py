from sqlmodel import SQLModel, Session, create_engine

from app.core.config import settings

# echo=True logs every SQL query to the console - useful while debugging,
# turn off (or leave, doesn't matter for a hackathon) before demo
engine = create_engine(settings.DATABASE_URL, echo=True)


def create_db_and_tables():
    """Call once on startup. Creates tables for every SQLModel model
    that has been imported somewhere before this runs."""
    SQLModel.metadata.create_all(engine)


def get_session():
    """FastAPI dependency - gives each request its own DB session
    and closes it automatically when the request is done."""
    with Session(engine) as session:
        yield session
