from fastapi import FastAPI
from datetime import datetime

app = FastAPI(title="Self Healing Application")

@app.get("/")
def home():
    return {
        "message": "FastAPI deployed through Jenkins!",
        "status": "UP"
    }

@app.get("/health")
def health():
    return {
        "application": "self-healing",
        "status": "HEALTHY",
        "timestamp": datetime.now().isoformat()
    }