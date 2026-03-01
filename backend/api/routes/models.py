"""FastAPI routes for model registry management."""

from __future__ import annotations

from pydantic import BaseModel
from fastapi import APIRouter, HTTPException

router = APIRouter(prefix="/api/models", tags=["models"])


# --- Request models ---

class RegisterModelRequest(BaseModel):
    name: str
    version: str
    source: str = ""
    description: str = ""
    framework: str = "PyTorch"
    tags: dict[str, str] = {}


class TransitionStageRequest(BaseModel):
    model_name: str
    version: str
    to_stage: str
    user: str = "system"
    comment: str = ""


class ApprovalActionRequest(BaseModel):
    request_id: str
    approver: str
    comment: str = ""


class CompareRequest(BaseModel):
    model_a: str
    version_a: str
    model_b: str
    version_b: str


# --- In-memory mock store ---

_models: dict[str, dict] = {
    "fraud-detector": {
        "name": "fraud-detector",
        "description": "LSTM-based fraud detection model",
        "framework": "PyTorch",
        "tags": {"team": "ml-platform"},
        "versions": [
            {"version": "2.1", "stage": "Production", "metrics": {"accuracy": 0.942, "f1": 0.91, "latency_ms": 45}, "status": "READY"},
            {"version": "2.0", "stage": "Archived", "metrics": {"accuracy": 0.924, "f1": 0.89}, "status": "READY"},
        ],
    },
    "recommendation-v4": {
        "name": "recommendation-v4",
        "description": "Collaborative filtering recommendation engine",
        "framework": "TensorFlow",
        "tags": {"team": "product"},
        "versions": [
            {"version": "4.0", "stage": "Staging", "metrics": {"accuracy": 0.887, "f1": 0.85, "latency_ms": 62}, "status": "READY"},
            {"version": "3.9", "stage": "Production", "metrics": {"accuracy": 0.878, "f1": 0.84}, "status": "READY"},
        ],
    },
    "text-summarizer": {
        "name": "text-summarizer",
        "description": "BERT-based text summarization",
        "framework": "Hugging Face",
        "tags": {"team": "nlp"},
        "versions": [
            {"version": "1.2", "stage": "Development", "metrics": {"accuracy": 0.856, "f1": 0.83}, "status": "READY"},
        ],
    },
    "image-classifier": {
        "name": "image-classifier",
        "description": "ResNet image classification model",
        "framework": "PyTorch",
        "tags": {"team": "vision"},
        "versions": [
            {"version": "5.2", "stage": "Staging", "metrics": {"accuracy": 0.912, "f1": 0.88, "latency_ms": 35}, "status": "READY"},
        ],
    },
    "ner-spacy": {
        "name": "ner-spacy",
        "description": "Named entity recognition with spaCy",
        "framework": "spaCy",
        "tags": {"team": "nlp"},
        "versions": [
            {"version": "3.1", "stage": "Production", "metrics": {"accuracy": 0.934, "f1": 0.92}, "status": "READY"},
        ],
    },
    "chatbot-gpt": {
        "name": "chatbot-gpt",
        "description": "GPT-based conversational chatbot",
        "framework": "OpenAI",
        "tags": {"team": "product"},
        "versions": [
            {"version": "2.0", "stage": "Staging", "metrics": {"accuracy": 0.891, "f1": 0.86}, "status": "READY"},
        ],
    },
}

_approvals: list[dict] = [
    {
        "id": "apr-001",
        "model_name": "fraud-detector",
        "version": "2.1",
        "from_stage": "Staging",
        "to_stage": "Production",
        "requester": "Sarah Chen",
        "status": "pending",
        "metrics": {"accuracy": 0.942, "f1": 0.91, "latency_ms": 45, "auc": 0.96},
        "comparison_notes": "+1.8% accuracy, -12ms latency, +0.02 AUC",
        "created_at": "2 hours ago",
    },
    {
        "id": "apr-002",
        "model_name": "recommendation-v4",
        "version": "4.0",
        "from_stage": "Staging",
        "to_stage": "Production",
        "requester": "James Wilson",
        "status": "pending",
        "metrics": {"accuracy": 0.887, "f1": 0.85, "latency_ms": 62},
        "comparison_notes": "+0.9% accuracy, +8ms latency",
        "created_at": "5 hours ago",
    },
    {
        "id": "apr-003",
        "model_name": "text-summarizer",
        "version": "1.2",
        "from_stage": "Development",
        "to_stage": "Staging",
        "requester": "Abdulhamid",
        "status": "pending",
        "metrics": {"accuracy": 0.856, "f1": 0.83},
        "comparison_notes": "",
        "auto_eligible": True,
        "created_at": "1 day ago",
    },
]

_decisions: list[dict] = [
    {"model_name": "ner-spacy", "version": "3.1", "transition": "Staging → Production", "status": "approved", "decided_by": "Sarah Chen", "date": "2 days ago"},
    {"model_name": "chatbot-gpt", "version": "2.0", "transition": "Dev → Staging", "status": "approved", "decided_by": "James Wilson", "date": "3 days ago"},
    {"model_name": "image-classifier", "version": "5.2", "transition": "Staging → Production", "status": "rejected", "decided_by": "Sarah Chen", "date": "5 days ago"},
]


# --- Endpoints ---

@router.get("/")
async def list_models():
    """List all registered models."""
    return {"models": list(_models.values()), "total": len(_models)}


@router.post("/")
async def register_model(req: RegisterModelRequest):
    """Register a new model."""
    if req.name not in _models:
        _models[req.name] = {
            "name": req.name,
            "description": req.description,
            "framework": req.framework,
            "tags": req.tags,
            "versions": [],
        }
    _models[req.name]["versions"].append({
        "version": req.version,
        "stage": "Development",
        "metrics": {},
        "status": "READY",
    })
    return _models[req.name]


@router.get("/{model_name}")
async def get_model(model_name: str):
    """Get model by name."""
    if model_name not in _models:
        raise HTTPException(404, f"Model {model_name} not found")
    return _models[model_name]


@router.delete("/{model_name}")
async def delete_model(model_name: str):
    """Delete a model."""
    if model_name not in _models:
        raise HTTPException(404, f"Model {model_name} not found")
    del _models[model_name]
    return {"status": "deleted"}


@router.get("/stages/{stage}")
async def get_models_by_stage(stage: str):
    """Get models filtered by stage."""
    result = []
    for model in _models.values():
        for v in model["versions"]:
            if v["stage"].lower() == stage.lower():
                result.append({**model, "current_version": v})
    return {"models": result, "total": len(result)}


@router.post("/transition")
async def transition_stage(req: TransitionStageRequest):
    """Transition a model version to a new stage."""
    if req.model_name not in _models:
        raise HTTPException(404, f"Model {req.model_name} not found")
    for v in _models[req.model_name]["versions"]:
        if v["version"] == req.version:
            old_stage = v["stage"]
            v["stage"] = req.to_stage
            return {"model_name": req.model_name, "version": req.version, "from_stage": old_stage, "to_stage": req.to_stage}
    raise HTTPException(404, f"Version {req.version} not found")


# --- Approval endpoints ---

@router.get("/approvals/pending")
async def get_pending_approvals():
    """Get all pending approval requests."""
    pending = [a for a in _approvals if a["status"] == "pending"]
    return {"approvals": pending, "total": len(pending)}


@router.get("/approvals/history")
async def get_approval_history():
    """Get approval decision history."""
    return {"decisions": _decisions}


@router.post("/approvals/approve")
async def approve_model(req: ApprovalActionRequest):
    """Approve a model transition request."""
    for a in _approvals:
        if a["id"] == req.request_id:
            a["status"] = "approved"
            _decisions.insert(0, {
                "model_name": a["model_name"],
                "version": a["version"],
                "transition": f"{a['from_stage']} → {a['to_stage']}",
                "status": "approved",
                "decided_by": req.approver,
                "date": "just now",
            })
            return {"status": "approved", "request_id": req.request_id}
    raise HTTPException(404, f"Approval request {req.request_id} not found")


@router.post("/approvals/reject")
async def reject_model(req: ApprovalActionRequest):
    """Reject a model transition request."""
    for a in _approvals:
        if a["id"] == req.request_id:
            a["status"] = "rejected"
            _decisions.insert(0, {
                "model_name": a["model_name"],
                "version": a["version"],
                "transition": f"{a['from_stage']} → {a['to_stage']}",
                "status": "rejected",
                "decided_by": req.approver,
                "date": "just now",
            })
            return {"status": "rejected", "request_id": req.request_id}
    raise HTTPException(404, f"Approval request {req.request_id} not found")


# --- Comparison endpoint ---

@router.post("/compare")
async def compare_models(req: CompareRequest):
    """Compare two model versions."""
    model_a = _models.get(req.model_a)
    model_b = _models.get(req.model_b)
    if not model_a or not model_b:
        raise HTTPException(404, "One or both models not found")

    v_a = next((v for v in model_a["versions"] if v["version"] == req.version_a), None)
    v_b = next((v for v in model_b["versions"] if v["version"] == req.version_b), None)
    if not v_a or not v_b:
        raise HTTPException(404, "One or both versions not found")

    metrics_a = v_a.get("metrics", {})
    metrics_b = v_b.get("metrics", {})
    all_keys = sorted(set(metrics_a) | set(metrics_b))

    return {
        "model_a": {"name": req.model_a, "version": req.version_a, "metrics": metrics_a},
        "model_b": {"name": req.model_b, "version": req.version_b, "metrics": metrics_b},
        "diffs": [
            {
                "metric": k,
                "value_a": metrics_a.get(k, 0),
                "value_b": metrics_b.get(k, 0),
                "diff": metrics_b.get(k, 0) - metrics_a.get(k, 0),
            }
            for k in all_keys
        ],
    }
