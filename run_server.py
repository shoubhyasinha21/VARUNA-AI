import os
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

# Import the FastAPI app
from api.main import app

DASHBOARD_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dashboard")

if os.path.exists(DASHBOARD_DIR):
    # Mount static assets (CSS, JS, images)
    app.mount("/static", StaticFiles(directory=DASHBOARD_DIR), name="static")

    @app.get("/")
    async def serve_index():
        index_file = os.path.join(DASHBOARD_DIR, "index.html")
        return FileResponse(index_file)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("run_server:app", host="0.0.0.0", port=8000, reload=True)