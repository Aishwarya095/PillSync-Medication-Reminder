import os
from typing import List
from pydantic_settings import BaseSettings, SettingsConfigDict


def normalize_database_url(raw_url: str) -> str:
    """Ensure Render/Neon/Heroku postgres:// URLs use SQLAlchemy 2.0 postgresql+psycopg2:// dialect."""
    url = (raw_url or "").strip()
    if url.startswith("postgres://"):
        return "postgresql+psycopg2://" + url[len("postgres://"):]
    if url.startswith("postgresql://"):
        return "postgresql+psycopg2://" + url[len("postgresql://"):]
    return url


_default_sqlite = "sqlite:////tmp/pillsync.db" if os.getenv("VERCEL") else "sqlite:///./pillsync.db"
_raw_db_url = os.getenv("DATABASE_URL") or os.getenv("POSTGRES_URL") or _default_sqlite
_extra_origins = [
    o.strip().rstrip("/")
    for o in (os.getenv("ALLOWED_ORIGINS", "") + "," + os.getenv("FRONTEND_URL", "")).split(",")
    if o.strip()
]


class Settings(BaseSettings):
    PROJECT_NAME: str = "PillSync API"
    VERSION: str = "1.0.0"
    API_V1_STR: str = "/api/v1"
    
    # Database: Default to SQLite for local dev (/tmp on Vercel); supports PostgreSQL via DATABASE_URL
    DATABASE_URL: str = normalize_database_url(_raw_db_url)

    # Optional AI Vision Keys for Cursive Handwriting Prescription OCR
    GEMINI_API_KEY: str = os.getenv("GEMINI_API_KEY", "")
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")

    # Optional External Notification Gateways (Email SMTP, Twilio SMS, FCM Server Key)
    SMTP_HOST: str = os.getenv("SMTP_HOST", "")
    SMTP_PORT: int = int(os.getenv("SMTP_PORT", "587"))
    SMTP_USER: str = os.getenv("SMTP_USER", "")
    SMTP_PASSWORD: str = os.getenv("SMTP_PASSWORD", "")
    SMTP_FROM_EMAIL: str = os.getenv("SMTP_FROM_EMAIL", "noreply@pillsync.app")
    SMTP_USE_TLS: bool = os.getenv("SMTP_USE_TLS", "true").lower() == "true"

    TWILIO_ACCOUNT_SID: str = os.getenv("TWILIO_ACCOUNT_SID", "")
    TWILIO_AUTH_TOKEN: str = os.getenv("TWILIO_AUTH_TOKEN", "")
    TWILIO_FROM_NUMBER: str = os.getenv("TWILIO_FROM_NUMBER", "")

    FCM_SERVER_KEY: str = os.getenv("FCM_SERVER_KEY", "")

    # Background Reminder & Expiry Scheduler (disabled automatically on serverless Vercel runtime)
    SCHEDULER_ENABLED: bool = os.getenv(
        "SCHEDULER_ENABLED",
        "false" if os.getenv("VERCEL") else "true",
    ).lower() == "true"
    SCHEDULER_INTERVAL_SECONDS: int = int(os.getenv("SCHEDULER_INTERVAL_SECONDS", "60"))

    # Google OAuth2 Sign-In
    GOOGLE_CLIENT_ID: str = os.getenv("GOOGLE_CLIENT_ID", "") or os.getenv("VITE_GOOGLE_CLIENT_ID", "")
    
    # Security
    SECRET_KEY: str = os.getenv("SECRET_KEY", "super-secret-key-change-in-production-pillsync-2026")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 7  # 7 days
    ALGORITHM: str = "HS256"
    
    # CORS
    BACKEND_CORS_ORIGINS: List[str] = [
        "http://localhost:3000",
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://127.0.0.1:3000",
        *_extra_origins,
    ]

    model_config = SettingsConfigDict(
        case_sensitive=True,
        env_file=".env",
        extra="allow"
    )


settings = Settings()

