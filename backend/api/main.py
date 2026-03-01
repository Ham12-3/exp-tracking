"""FastAPI application for MLFlow Hub."""

from __future__ import annotations

from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from backend.api.routes import experiments, models, settings


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application startup and shutdown events."""
    print("MLFlow Hub API starting up...")
    yield
    print("MLFlow Hub API shutting down...")


app = FastAPI(
    title="MLFlow Hub API",
    description="MLOps Experiment Tracking & Model Registry System",
    version="1.0.0",
    lifespan=lifespan,
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000", "*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(experiments.router)
app.include_router(models.router)
app.include_router(settings.router)


@app.get("/api/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy", "service": "mlflow-hub", "version": "1.0.0"}


@app.get("/api/dashboard/stats")
async def dashboard_stats():
    """Get dashboard overview statistics."""
    return {
        "total_experiments": 1247,
        "active_models": 89,
        "pending_approvals": 3,
        "avg_accuracy": 94.2,
        "recent_activity": [
            {"type": "experiment", "message": "fraud-detection-lstm completed run #847", "time": "2 min ago", "status": "success"},
            {"type": "approval", "message": "recommendation-v4.0 promoted to Staging", "time": "15 min ago", "status": "info"},
            {"type": "model", "message": "text-summarizer-v1.2 registered", "time": "1 hour ago", "status": "info"},
            {"type": "alert", "message": "image-classifier-v5.1 accuracy dropped below threshold", "time": "2 hours ago", "status": "warning"},
            {"type": "experiment", "message": "ner-spacy training failed on run #234", "time": "3 hours ago", "status": "error"},
        ],
    }


@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    """Global exception handler."""
    return JSONResponse(
        status_code=500,
        content={"detail": str(exc), "type": type(exc).__name__},
    )
