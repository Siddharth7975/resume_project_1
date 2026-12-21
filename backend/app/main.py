
from fastapi import FastAPI

# Initialize FastAPI application
app = FastAPI(
    title="AI Career Intelligence & Skill Gap Analyzer",
    description="An AI-powered platform for career readiness and skill gap analysis.",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to AI Career Intelligence & Skill Gap Analyzer!",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "AI Career Intelligence Backend"
    }
