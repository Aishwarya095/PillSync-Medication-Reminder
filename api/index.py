from backend.app.main import app
from backend.app.core.init_db import init_db

# Ensure tables and demo records exist even if serverless adapter omits lifespan startup
init_db()
