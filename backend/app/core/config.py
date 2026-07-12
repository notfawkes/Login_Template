from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # Neon Postgres connection string
    # Format: postgresql://user:password@ep-xyz.neon.tech/dbname
    DATABASE_URL: str

    # Used later for signing JWTs (email/password auth + passwordless)
    SECRET_KEY: str = "change-me-before-hackathon-demo"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60

    # Frontend URL, used for CORS + magic link redirects later
    FRONTEND_URL: str = "http://localhost:3000"

    class Config:
        env_file = ".env"


settings = Settings()
