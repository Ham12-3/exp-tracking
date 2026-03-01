"""FastAPI routes for experiment management."""

from __future__ import annotations

from pydantic import BaseModel
from fastapi import APIRouter, HTTPException

router = APIRouter(prefix="/api/experiments", tags=["experiments"])


# --- Request/Response models ---

class CreateExperimentRequest(BaseModel):
    name: str
    artifact_location: str | None = None
    tags: dict[str, str] = {}


class CreateRunRequest(BaseModel):
    experiment_id: str
    run_name: str | None = None
    tags: dict[str, str] = {}


class LogMetricsRequest(BaseModel):
    run_id: str
    metrics: dict[str, float]
    step: int = 0


class LogParamsRequest(BaseModel):
    run_id: str
    params: dict[str, str]


class EndRunRequest(BaseModel):
    run_id: str
    status: str = "FINISHED"


class SearchRequest(BaseModel):
    filter_string: str = ""
    max_results: int = 100
    order_by: list[str] = []


# --- In-memory mock store for demo ---

_experiments: dict[str, dict] = {
    "1": {"experiment_id": "1", "name": "fraud-detection-lstm", "lifecycle_stage": "active", "tags": {"team": "ml-platform"}},
    "2": {"experiment_id": "2", "name": "recommendation-engine", "lifecycle_stage": "active", "tags": {"team": "product"}},
    "3": {"experiment_id": "3", "name": "text-summarizer-bert", "lifecycle_stage": "active", "tags": {"team": "nlp"}},
    "4": {"experiment_id": "4", "name": "image-classifier-resnet", "lifecycle_stage": "active", "tags": {"team": "vision"}},
}

_runs: dict[str, dict] = {
    "run-001": {"run_id": "run-001", "experiment_id": "1", "status": "FINISHED", "metrics": {"accuracy": 0.942, "f1": 0.91, "loss": 0.058}, "params": {"learning_rate": "0.001", "epochs": "50", "batch_size": "32"}},
    "run-002": {"run_id": "run-002", "experiment_id": "1", "status": "RUNNING", "metrics": {"accuracy": 0.938, "f1": 0.89}, "params": {"learning_rate": "0.0005", "epochs": "100"}},
    "run-003": {"run_id": "run-003", "experiment_id": "2", "status": "FINISHED", "metrics": {"accuracy": 0.887, "f1": 0.85, "latency_ms": 62}, "params": {"model_type": "collaborative_filtering"}},
    "run-004": {"run_id": "run-004", "experiment_id": "3", "status": "FAILED", "metrics": {"rouge_1": 0.45}, "params": {"model": "bert-base"}},
}

_counter = 5


# --- Endpoints ---

@router.get("/")
async def list_experiments(limit: int = 100, offset: int = 0):
    """List all experiments with pagination."""
    exps = list(_experiments.values())
    return {"experiments": exps[offset : offset + limit], "total": len(exps)}


@router.post("/")
async def create_experiment(req: CreateExperimentRequest):
    """Create a new experiment."""
    global _counter
    exp_id = str(_counter)
    _counter += 1
    exp = {"experiment_id": exp_id, "name": req.name, "lifecycle_stage": "active", "tags": req.tags}
    _experiments[exp_id] = exp
    return exp


@router.get("/{experiment_id}")
async def get_experiment(experiment_id: str):
    """Get experiment by ID."""
    if experiment_id not in _experiments:
        raise HTTPException(404, f"Experiment {experiment_id} not found")
    return _experiments[experiment_id]


@router.delete("/{experiment_id}")
async def delete_experiment(experiment_id: str):
    """Delete an experiment."""
    if experiment_id not in _experiments:
        raise HTTPException(404, f"Experiment {experiment_id} not found")
    del _experiments[experiment_id]
    return {"status": "deleted"}


@router.get("/{experiment_id}/runs")
async def list_runs(experiment_id: str):
    """List runs for an experiment."""
    runs = [r for r in _runs.values() if r["experiment_id"] == experiment_id]
    return {"runs": runs, "total": len(runs)}


@router.post("/runs")
async def create_run(req: CreateRunRequest):
    """Create a new run."""
    global _counter
    run_id = f"run-{_counter:03d}"
    _counter += 1
    run = {
        "run_id": run_id,
        "experiment_id": req.experiment_id,
        "status": "RUNNING",
        "metrics": {},
        "params": {},
        "tags": req.tags,
    }
    _runs[run_id] = run
    return run


@router.post("/runs/metrics")
async def log_metrics(req: LogMetricsRequest):
    """Log metrics for a run."""
    if req.run_id not in _runs:
        raise HTTPException(404, f"Run {req.run_id} not found")
    _runs[req.run_id]["metrics"].update(req.metrics)
    return {"status": "ok"}


@router.post("/runs/params")
async def log_params(req: LogParamsRequest):
    """Log parameters for a run."""
    if req.run_id not in _runs:
        raise HTTPException(404, f"Run {req.run_id} not found")
    _runs[req.run_id]["params"].update(req.params)
    return {"status": "ok"}


@router.post("/runs/end")
async def end_run(req: EndRunRequest):
    """End a run."""
    if req.run_id not in _runs:
        raise HTTPException(404, f"Run {req.run_id} not found")
    _runs[req.run_id]["status"] = req.status
    return {"status": "ok"}


@router.post("/search")
async def search_experiments(req: SearchRequest):
    """Search experiments with filters."""
    results = list(_experiments.values())
    if req.filter_string:
        results = [e for e in results if req.filter_string.lower() in e["name"].lower()]
    return {"experiments": results[: req.max_results], "total": len(results)}
