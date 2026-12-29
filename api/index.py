import traceback
from fastapi import FastAPI
from fastapi.responses import JSONResponse


def _load_app() -> FastAPI:
    try:
        from backend.app.main import app as real_app
        from backend.app.core.init_db import init_db

        # Ensure tables and demo records exist on cold start without crashing ASGI app import
        try:
            init_db()
        except Exception as exc:
            print(f"Cold-start init_db warning: {exc}")
            traceback.print_exc()

        return real_app
    except Exception as boot_exc:
        boot_trace = traceback.format_exc()
        print(f"CRITICAL ASGI BOOT ERROR: {boot_exc}\n{boot_trace}")
        fallback = FastAPI(title="PillSync Boot Diagnostics")

        @fallback.api_route("/{full_path:path}", methods=["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"])
        async def _boot_error(full_path: str = ""):
            return JSONResponse(
                status_code=500,
                content={
                    "status": "error",
                    "error": str(boot_exc),
                    "traceback": boot_trace,
                },
            )

        return fallback


app = _load_app()
