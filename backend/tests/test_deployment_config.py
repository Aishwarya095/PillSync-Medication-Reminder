from pathlib import Path
import json
from backend.app.core.config import normalize_database_url


def test_01_normalize_database_url_for_cloud_postgres():
    assert (
        normalize_database_url("postgres://user:pass@host:5432/db")
        == "postgresql+psycopg2://user:pass@host:5432/db"
    )
    assert (
        normalize_database_url(
            "postgres://user:pass@ep.neon.tech/neondb?sslmode=require&channel_binding=require"
        )
        == "postgresql+psycopg2://user:pass@ep.neon.tech/neondb?sslmode=require"
    )
    assert (
        normalize_database_url("postgresql://user:pass@host:5432/db")
        == "postgresql+psycopg2://user:pass@host:5432/db"
    )
    assert normalize_database_url("sqlite:///./pillsync.db") == "sqlite:///./pillsync.db"


def test_02_vercel_and_render_deployment_files_valid():
    root = Path(__file__).resolve().parents[2]
    assert (root / "api" / "index.py").exists()
    assert (root / "requirements.txt").exists()
    assert (root / "render.yaml").exists()
    assert (root / "frontend" / "vercel.json").exists()

    vercel_cfg = json.loads((root / "vercel.json").read_text(encoding="utf-8"))
    # Services mode validation
    for invalid_top_key in ("buildCommand", "outputDirectory", "framework", "installCommand"):
        assert invalid_top_key not in vercel_cfg
    assert "backend" in vercel_cfg["services"]
    assert "frontend" in vercel_cfg["services"]
    assert vercel_cfg["rewrites"][0]["destination"] == {"service": "backend"}
    assert vercel_cfg["rewrites"][-1]["destination"] == {"service": "frontend"}
