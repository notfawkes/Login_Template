from datetime import datetime
from typing import Optional

from sqlmodel import SQLModel, Field


class User(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    email: str = Field(unique=True, index=True)

    # Nullable because OAuth/magic-link users won't have a password.
    # Your teammate's email/password signup will fill this in.
    hashed_password: Optional[str] = None

    # Nullable, filled in by your OAuth/magic-link flow later.
    auth_provider: Optional[str] = None  # "google" | "github" | "email_link" | "password"

    created_at: datetime = Field(default_factory=datetime.utcnow)
