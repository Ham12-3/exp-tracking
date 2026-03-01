"""Tests for the models API."""

from fastapi.testclient import TestClient
from backend.api.main import app

client = TestClient(app)


def test_list_models():
    response = client.get("/api/models/")
    assert response.status_code == 200
    data = response.json()
    assert "models" in data
    assert data["total"] >= 1


def test_get_model():
    response = client.get("/api/models/fraud-detector")
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "fraud-detector"
    assert "versions" in data


def test_get_model_not_found():
    response = client.get("/api/models/nonexistent")
    assert response.status_code == 404


def test_register_model():
    response = client.post("/api/models/", json={"name": "test-model", "version": "1.0", "framework": "PyTorch"})
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "test-model"


def test_get_pending_approvals():
    response = client.get("/api/models/approvals/pending")
    assert response.status_code == 200
    data = response.json()
    assert "approvals" in data
    assert data["total"] >= 1


def test_approval_history():
    response = client.get("/api/models/approvals/history")
    assert response.status_code == 200
    data = response.json()
    assert "decisions" in data


def test_approve_model():
    response = client.post("/api/models/approvals/approve", json={
        "request_id": "apr-001",
        "approver": "Test User",
        "comment": "Looks good",
    })
    assert response.status_code == 200
    assert response.json()["status"] == "approved"


def test_compare_models():
    response = client.post("/api/models/compare", json={
        "model_a": "fraud-detector",
        "version_a": "2.1",
        "model_b": "recommendation-v4",
        "version_b": "4.0",
    })
    assert response.status_code == 200
    data = response.json()
    assert "diffs" in data
    assert "model_a" in data
