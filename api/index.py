import os
import sys
import traceback

# Ensure root project directory is on sys.path so Vercel can find app.py, database.py, etc.
root_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if root_dir not in sys.path:
    sys.path.insert(0, root_dir)

try:
    from app import app
except Exception as startup_err:
    from fastapi import FastAPI
    from fastapi.responses import JSONResponse

    _err_trace = traceback.format_exc()
    app = FastAPI(title="ChoreHarmony Startup Diagnostics")

    @app.api_route("/{full_path:path}", methods=["GET", "POST", "PUT", "DELETE", "PATCH", "OPTIONS"])
    def startup_error_handler(full_path: str = ""):
        return JSONResponse(
            status_code=500,
            content={
                "error": "Startup import failed",
                "type": type(startup_err).__name__,
                "detail": str(startup_err),
                "cwd": os.getcwd(),
                "root_dir": root_dir,
                "root_files": sorted(os.listdir(root_dir)) if os.path.exists(root_dir) else [],
                "traceback": _err_trace,
            },
        )
