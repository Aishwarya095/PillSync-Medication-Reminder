import traceback
from backend.app.main import app
from backend.app.core.init_db import init_db

# Ensure tables and demo records exist on cold start without crashing ASGI app import
try:
    init_db()
except Exception as exc:
    print(f"Cold-start init_db warning: {exc}")
    traceback.print_exc()
