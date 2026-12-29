import json
import traceback

try:
    from backend.app.main import app
    from backend.app.core.init_db import init_db

    # Ensure tables and demo records exist on cold start without crashing ASGI app import
    try:
        init_db()
    except Exception as exc:
        print(f"Cold-start init_db warning: {exc}")
        traceback.print_exc()
except Exception as boot_exc:
    _boot_trace = traceback.format_exc()
    print(f"CRITICAL ASGI BOOT ERROR: {boot_exc}\n{_boot_trace}")

    async def app(scope, receive, send):
        if scope.get("type") != "http":
            return
        payload = json.dumps(
            {
                "status": "error",
                "error": str(boot_exc),
                "traceback": _boot_trace,
            }
        ).encode("utf-8")
        await send(
            {
                "type": "http.response.start",
                "status": 500,
                "headers": [
                    (b"content-type", b"application/json"),
                    (b"content-length", str(len(payload)).encode("ascii")),
                ],
            }
        )
        await send({"type": "http.response.body", "body": payload})
