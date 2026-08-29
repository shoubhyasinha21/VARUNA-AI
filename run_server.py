import os
import uvicorn
from fastapi.staticfiles import StaticFiles

# 1. Import the existing FastAPI application instance
from api.main import app

# 2. Resolve absolute path to the dashboard directory
DASHBOARD_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dashboard")

# 3. Mount dashboard frontend if the directory exists
if os.path.exists(DASHBOARD_DIR):
    app.mount("/", StaticFiles(directory=DASHBOARD_DIR, html=True), name="dashboard")
else:
    print(f"[Warning] Dashboard directory not found at: {DASHBOARD_DIR}")

# 4. Local execution runner
if __name__ == "__main__":
    print("[Starting] VARUNA-AI Severe Weather Nowcasting Engine & Dashboard...")
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run("run_server:app", host="0.0.0.0", port=port, reload=True)