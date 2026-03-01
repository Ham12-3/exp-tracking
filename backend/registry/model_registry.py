"""Model registry management wrapping MLflow model registry."""

from __future__ import annotations

from typing import Any

from mlflow.tracking import MlflowClient


class ModelRegistryError(Exception):
    """Base exception for model registry errors."""


class ModelRegistry:
    """Manages registered models and versions via MLflow."""

    def __init__(self, client: MlflowClient) -> None:
        self.client = client

    def register_model(
        self, name: str, source: str, description: str = "", tags: dict[str, str] | None = None
    ) -> dict[str, Any]:
        """Register a new model or create a new version of an existing model."""
        try:
            self.client.create_registered_model(name, description=description, tags=tags or {})
        except Exception:
            pass  # Model may already exist
        mv = self.client.create_model_version(name, source=source, description=description, tags=tags or {})
        return {
            "name": mv.name,
            "version": mv.version,
            "source": mv.source,
            "status": mv.status,
            "description": mv.description,
        }

    def get_model(self, name: str) -> dict[str, Any]:
        """Get registered model details."""
        model = self.client.get_registered_model(name)
        return {
            "name": model.name,
            "description": model.description,
            "tags": dict(model.tags),
            "latest_versions": [
                {"version": v.version, "stage": v.current_stage, "status": v.status}
                for v in (model.latest_versions or [])
            ],
        }

    def list_models(self, max_results: int = 100) -> list[dict[str, Any]]:
        """List all registered models."""
        models = self.client.search_registered_models(max_results=max_results)
        return [
            {
                "name": m.name,
                "description": m.description,
                "tags": dict(m.tags),
                "latest_versions": [
                    {"version": v.version, "stage": v.current_stage}
                    for v in (m.latest_versions or [])
                ],
            }
            for m in models
        ]

    def delete_model(self, name: str) -> None:
        """Delete a registered model and all its versions."""
        self.client.delete_registered_model(name)

    def search_models(self, filter_string: str = "", max_results: int = 100) -> list[dict[str, Any]]:
        """Search models with filters."""
        models = self.client.search_registered_models(
            filter_string=filter_string, max_results=max_results
        )
        return [{"name": m.name, "description": m.description, "tags": dict(m.tags)} for m in models]

    def get_model_version(self, name: str, version: str) -> dict[str, Any]:
        """Get a specific model version."""
        mv = self.client.get_model_version(name, version)
        return {
            "name": mv.name,
            "version": mv.version,
            "stage": mv.current_stage,
            "source": mv.source,
            "status": mv.status,
            "description": mv.description,
            "tags": dict(mv.tags),
        }

    def list_model_versions(self, name: str) -> list[dict[str, Any]]:
        """List all versions of a model."""
        versions = self.client.search_model_versions(f"name='{name}'")
        return [
            {
                "version": v.version,
                "stage": v.current_stage,
                "source": v.source,
                "status": v.status,
                "description": v.description,
            }
            for v in versions
        ]

    def get_latest_versions(self, name: str, stages: list[str] | None = None) -> list[dict[str, Any]]:
        """Get the latest version of a model for each stage."""
        versions = self.client.get_latest_versions(name, stages=stages)
        return [
            {"version": v.version, "stage": v.current_stage, "status": v.status}
            for v in versions
        ]
