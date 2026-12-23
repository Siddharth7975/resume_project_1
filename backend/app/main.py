import logging

from sqlalchemy import text
from sqlalchemy.orm import Session
from fastapi import FastAPI, Depends, HTTPException

from app.core.database import get_db
from app.core.logging_config import setup_logging


import logging

from fastapi import FastAPI

from app.core.logging_config import setup_logging

from app.api.routes.resume import router as resume_router


setup_logging()

logger = logging.getLogger(__name__)


app = FastAPI(
    title="AI Career Intelligence & Skill Gap Analyzer",
    description="An AI-powered platform for career readiness and skill gap analysis.",
    version="1.0.0"
)


@app.get("/")
def home():

    logger.info("Root endpoint accessed")

    return {
        "message": "Welcome to AI Career Intelligence & Skill Gap Analyzer!",
        "status": "running"
    }


@app.get("/health")
def health_check():

    logger.info("Health check requested")

    return {
        "status": "healthy",
        "service": "AI Career Intelligence Backend"
    }



@app.get("/health/database")
def database_health(db: Session = Depends(get_db)):

    try:
        db.execute(text("SELECT 1"))

        logger.info("Database health check successful")

        return {
            "status": "healthy",
            "database": "connected"
        }

    except Exception:
        logger.exception("Database health check failed")

        raise HTTPException(
            status_code=503,
            detail="Database connection unavailable"
        )


app.include_router(
    resume_router,
    prefix="/api/resume",
    tags=["Resume Intelligence"]
)
