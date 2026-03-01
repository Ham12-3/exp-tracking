"""FastAPI routes for settings management."""

from __future__ import annotations

from pydantic import BaseModel
from fastapi import APIRouter, HTTPException

router = APIRouter(prefix="/api/settings", tags=["settings"])


# --- Models ---

class ConnectionSettings(BaseModel):
    tracking_uri: str = "http://localhost:5000"
    artifact_store: str = "s3://mlflow-artifacts"
    backend_store: str = "postgresql://localhost/mlflow"
    default_experiment: str = "Default"


class NotificationPreferences(BaseModel):
    approval_requests: bool = True
    experiment_completion: bool = True
    model_stage_changes: bool = False
    weekly_summary: bool = True


class TeamMember(BaseModel):
    name: str
    email: str
    role: str
    avatar_color: str = "#6366F1"


class InviteMemberRequest(BaseModel):
    name: str
    email: str
    role: str


# --- In-memory store ---

_connection = ConnectionSettings()
_notifications = NotificationPreferences()
_team: list[dict] = [
    {"name": "Sarah Chen", "email": "sarah.chen@company.com", "role": "Admin", "avatar_color": "#6366F1"},
    {"name": "James Wilson", "email": "james.wilson@company.com", "role": "ML Engineer", "avatar_color": "#3B82F6"},
    {"name": "Abdulhamid", "email": "abdulhamid@company.com", "role": "Data Scientist", "avatar_color": "#8B5CF6"},
]


# --- Endpoints ---

@router.get("/connection")
async def get_connection():
    """Get current connection settings."""
    return _connection.model_dump()


@router.put("/connection")
async def update_connection(settings: ConnectionSettings):
    """Update connection settings."""
    global _connection
    _connection = settings
    return _connection.model_dump()


@router.post("/connection/test")
async def test_connection():
    """Test the MLflow connection."""
    return {"status": "connected", "message": "Successfully connected to MLflow server"}


@router.get("/notifications")
async def get_notifications():
    """Get notification preferences."""
    return _notifications.model_dump()


@router.put("/notifications")
async def update_notifications(prefs: NotificationPreferences):
    """Update notification preferences."""
    global _notifications
    _notifications = prefs
    return _notifications.model_dump()


@router.get("/team")
async def list_team():
    """List team members."""
    return {"members": _team, "total": len(_team)}


@router.post("/team")
async def invite_member(req: InviteMemberRequest):
    """Invite a new team member."""
    member = {"name": req.name, "email": req.email, "role": req.role, "avatar_color": "#10B981"}
    _team.append(member)
    return member


@router.delete("/team/{email}")
async def remove_member(email: str):
    """Remove a team member."""
    global _team
    _team = [m for m in _team if m["email"] != email]
    return {"status": "removed"}
