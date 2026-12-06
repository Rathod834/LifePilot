
from fastapi import FastAPI, Depends
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.core.config import settings
from app.db.session import get_db


app = FastAPI(
    title=settings.APP_NAME,
    description="AI-powered everyday assistance platform",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to LifePilot API",
        "status": "Running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


@app.get("/db-health")
def database_health(db: Session = Depends(get_db)):
    db.execute(text("SELECT 1"))

    return {
        "database": "connected",
        "status": "healthy"
    }
