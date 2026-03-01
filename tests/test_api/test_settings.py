"""Tests for the settings API."""

from fastapi.testclient import TestClient
from backend.api.main import app

client = TestClient(app)


def test_get_connection_settings():
    response = client.get("/api/settings/connection")
    assert response.status_code == 200
    data = response.json()
    assert "tracking_uri" in data
    assert "artifact_store" in data


def test_update_connection_settings():
    response = client.put("/api/settings/connection", json={
        "tracking_uri": "http://new-server:5000",
        "artifact_store": "s3://new-bucket",
        "backend_store": "postgresql://new-db/mlflow",
        "default_experiment": "New Default",
    })
    assert response.status_code == 200
    assert response.json()["tracking_uri"] == "http://new-server:5000"


def test_test_connection():
    response = client.post("/api/settings/connection/test")
    assert response.status_code == 200
    assert response.json()["status"] == "connected"


def test_get_notifications():
    response = client.get("/api/settings/notifications")
    assert response.status_code == 200
    data = response.json()
    assert "approval_requests" in data


def test_update_notifications():
    response = client.put("/api/settings/notifications", json={
        "approval_requests": True,
        "experiment_completion": False,
        "model_stage_changes": True,
        "weekly_summary": False,
    })
    assert response.status_code == 200
    assert response.json()["experiment_completion"] is False


def test_list_team():
    response = client.get("/api/settings/team")
    assert response.status_code == 200
    data = response.json()
    assert "members" in data
    assert data["total"] >= 1


def test_invite_member():
    response = client.post("/api/settings/team", json={
        "name": "New User",
        "email": "new@company.com",
        "role": "Viewer",
    })
    assert response.status_code == 200
    assert response.json()["name"] == "New User"
