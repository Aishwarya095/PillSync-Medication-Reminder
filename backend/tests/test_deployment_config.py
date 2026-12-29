from backend.app.core.config import Settings


def test_settings_normalizes_postgres_url_from_env_override():
    s = Settings(
        DATABASE_URL="postgres://u:p@ep-cool.neon.tech/neondb?sslmode=require&channel_binding=require"
    )
    assert s.DATABASE_URL == "postgresql+psycopg2://u:p@ep-cool.neon.tech/neondb?sslmode=require"


def test_settings_normalizes_postgresql_scheme():
    s = Settings(
        DATABASE_URL="postgresql://u:p@db.example.com:5432/pillsync?sslmode=require&supa=base-pooler.x"
    )
    assert s.DATABASE_URL == "postgresql+psycopg2://u:p@db.example.com:5432/pillsync?sslmode=require"
