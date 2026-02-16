from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from routes import predict
import os

app = FastAPI(title="Insurance Premium Prediction API")

# Include the predict router
app.include_router(predict.router)

# Enable CORS so frontend can call /predict
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # Allow all origins (or restrict to your frontend URL)
    allow_credentials=True,
    allow_methods=["*"],   # Allow GET, POST, OPTIONS, etc.
    allow_headers=["*"],
)

# Serve frontend folder as /static
app.mount("/static", StaticFiles(directory="frontend"), name="static")

# Serve index.html at root
@app.get("/", response_class=HTMLResponse)
def serve_frontend():
    with open(os.path.join("frontend", "index.html"), "r", encoding="utf-8") as f:
        return f.read()
