"""Core experiment tracking with MLflow integration."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import Any

import mlflow
from mlflow.tracking import MlflowClient
from mlflow.entities import ViewType


class RunStatus(str, Enum):
    RUNNING = "RUNNING"
    COMPLETED = "FINISHED"
    FAILED = "FAILED"
    KILLED = "KILLED"


@dataclass
class RunInfo:
    run_id: str
    experiment_id: str
    status: str
    start_time: datetime
    end_time: datetime | None = None
    artifact_uri: str = ""
    tags: dict[str, str] = field(default_factory=dict)


class ExperimentTrackerError(Exception):
    """Base exception for experiment tracking errors."""


class ExperimentTracker:
    """Wraps MLflow client for experiment and run management."""

    def __init__(self, tracking_uri: str = "http://localhost:5000") -> None:
        mlflow.set_tracking_uri(tracking_uri)
        self.client = MlflowClient(tracking_uri)
        self.tracking_uri = tracking_uri

    def create_experiment(
        self, name: str, artifact_location: str | None = None, tags: dict[str, str] | None = None
    ) -> str:
        """Create a new experiment and return its ID."""
        try:
            experiment_id = self.client.create_experiment(
                name, artifact_location=artifact_location, tags=tags or {}
            )
            return experiment_id
        except Exception as e:
            raise ExperimentTrackerError(f"Failed to create experiment '{name}': {e}") from e

    def get_experiment(self, experiment_id: str) -> dict[str, Any]:
        """Get experiment details by ID."""
        exp = self.client.get_experiment(experiment_id)
        return {
            "experiment_id": exp.experiment_id,
            "name": exp.name,
            "artifact_location": exp.artifact_location,
            "lifecycle_stage": exp.lifecycle_stage,
            "tags": dict(exp.tags),
        }

    def list_experiments(self, view_type: str = "ACTIVE_ONLY") -> list[dict[str, Any]]:
        """List all experiments."""
        vt = getattr(ViewType, view_type, ViewType.ACTIVE_ONLY)
        experiments = self.client.search_experiments(view_type=vt)
        return [
            {
                "experiment_id": e.experiment_id,
                "name": e.name,
                "artifact_location": e.artifact_location,
                "lifecycle_stage": e.lifecycle_stage,
                "tags": dict(e.tags),
            }
            for e in experiments
        ]

    def delete_experiment(self, experiment_id: str) -> None:
        """Delete an experiment by ID."""
        self.client.delete_experiment(experiment_id)

    def search_experiments(
        self, filter_string: str = "", max_results: int = 100, order_by: list[str] | None = None
    ) -> list[dict[str, Any]]:
        """Search experiments with filters."""
        experiments = self.client.search_experiments(
            filter_string=filter_string, max_results=max_results, order_by=order_by or []
        )
        return [
            {
                "experiment_id": e.experiment_id,
                "name": e.name,
                "lifecycle_stage": e.lifecycle_stage,
                "tags": dict(e.tags),
            }
            for e in experiments
        ]

    def create_run(
        self, experiment_id: str, run_name: str | None = None, tags: dict[str, str] | None = None
    ) -> RunInfo:
        """Create a new run in an experiment."""
        run = self.client.create_run(experiment_id, run_name=run_name, tags=tags or {})
        return RunInfo(
            run_id=run.info.run_id,
            experiment_id=run.info.experiment_id,
            status=run.info.status,
            start_time=datetime.fromtimestamp(run.info.start_time / 1000),
            artifact_uri=run.info.artifact_uri or "",
            tags=dict(run.data.tags),
        )

    def get_run(self, run_id: str) -> dict[str, Any]:
        """Get run details by ID."""
        run = self.client.get_run(run_id)
        return {
            "run_id": run.info.run_id,
            "experiment_id": run.info.experiment_id,
            "status": run.info.status,
            "start_time": run.info.start_time,
            "end_time": run.info.end_time,
            "metrics": dict(run.data.metrics),
            "params": dict(run.data.params),
            "tags": dict(run.data.tags),
            "artifact_uri": run.info.artifact_uri,
        }

    def list_runs(
        self,
        experiment_id: str,
        filter_string: str = "",
        max_results: int = 100,
        order_by: list[str] | None = None,
    ) -> list[dict[str, Any]]:
        """List runs for an experiment with optional filters."""
        runs = self.client.search_runs(
            experiment_ids=[experiment_id],
            filter_string=filter_string,
            max_results=max_results,
            order_by=order_by or ["start_time DESC"],
        )
        return [
            {
                "run_id": r.info.run_id,
                "status": r.info.status,
                "start_time": r.info.start_time,
                "end_time": r.info.end_time,
                "metrics": dict(r.data.metrics),
                "params": dict(r.data.params),
                "tags": dict(r.data.tags),
            }
            for r in runs
        ]

    def end_run(self, run_id: str, status: RunStatus = RunStatus.COMPLETED) -> None:
        """End a run with the given status."""
        self.client.set_terminated(run_id, status=status.value)

    def log_param(self, run_id: str, key: str, value: str) -> None:
        """Log a single parameter."""
        self.client.log_param(run_id, key, value)

    def log_params(self, run_id: str, params: dict[str, str]) -> None:
        """Log multiple parameters."""
        for key, value in params.items():
            self.client.log_param(run_id, key, str(value))

    def log_metric(self, run_id: str, key: str, value: float, step: int = 0) -> None:
        """Log a single metric."""
        self.client.log_metric(run_id, key, value, step=step)

    def log_metrics(self, run_id: str, metrics: dict[str, float], step: int = 0) -> None:
        """Log multiple metrics."""
        for key, value in metrics.items():
            self.client.log_metric(run_id, key, value, step=step)
