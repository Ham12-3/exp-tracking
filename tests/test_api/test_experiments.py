"""Tests for the experiments API."""

import pytest
from fastapi.testclient import TestClient
from backend.api.main import app

client = TestClient(app)


def test_health_check():
    response = client.get("/api/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert data["service"] == "mlflow-hub"


def test_list_experiments():
    response = client.get("/api/experiments/")
    assert response.status_code == 200
    data = response.json()
    assert "experiments" in data
    assert "total" in data
    assert data["total"] >= 1


def test_get_experiment():
    response = client.get("/api/experiments/1")
    assert response.status_code == 200
    data = response.json()
    assert data["experiment_id"] == "1"
    assert "name" in data


def test_get_experiment_not_found():
    response = client.get("/api/experiments/999")
    assert response.status_code == 404


def test_create_experiment():
    response = client.post("/api/experiments/", json={"name": "test-experiment", "tags": {"env": "test"}})
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "test-experiment"
    assert data["lifecycle_stage"] == "active"


def test_search_experiments():
    response = client.post("/api/experiments/search", json={"filter_string": "fraud"})
    assert response.status_code == 200
    data = response.json()
    assert all("fraud" in e["name"] for e in data["experiments"])


def test_list_runs():
    response = client.get("/api/experiments/1/runs")
    assert response.status_code == 200
    data = response.json()
    assert "runs" in data


def test_dashboard_stats():
    response = client.get("/api/dashboard/stats")
    assert response.status_code == 200
    data = response.json()
    assert "total_experiments" in data
    assert "active_models" in data
    assert "recent_activity" in data
