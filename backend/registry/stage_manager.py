"""Model stage/lifecycle management."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import Any

from mlflow.tracking import MlflowClient


class Stage(str, Enum):
    DEVELOPMENT = "Development"
    STAGING = "Staging"
    PRODUCTION = "Production"
    ARCHIVED = "Archived"


VALID_TRANSITIONS: dict[Stage, list[Stage]] = {
    Stage.DEVELOPMENT: [Stage.STAGING, Stage.ARCHIVED],
    Stage.STAGING: [Stage.PRODUCTION, Stage.DEVELOPMENT, Stage.ARCHIVED],
    Stage.PRODUCTION: [Stage.STAGING, Stage.ARCHIVED],
    Stage.ARCHIVED: [Stage.DEVELOPMENT],
}


@dataclass
class TransitionRecord:
    model_name: str
    version: str
    from_stage: Stage
    to_stage: Stage
    timestamp: datetime
    user: str
    comment: str = ""


class StageTransitionError(Exception):
    """Raised when a stage transition is invalid."""


class StageManager:
    """Manages model stage transitions with validation rules."""

    def __init__(self, client: MlflowClient) -> None:
        self.client = client
        self._history: list[TransitionRecord] = []

    def validate_transition(self, from_stage: Stage, to_stage: Stage) -> bool:
        """Check if a stage transition is valid."""
        return to_stage in VALID_TRANSITIONS.get(from_stage, [])

    def transition_stage(
        self, model_name: str, version: str, to_stage: Stage, user: str = "system", comment: str = ""
    ) -> TransitionRecord:
        """Transition a model version to a new stage."""
        mv = self.client.get_model_version(model_name, version)
        from_stage = Stage(mv.current_stage) if mv.current_stage else Stage.DEVELOPMENT

        if not self.validate_transition(from_stage, to_stage):
            raise StageTransitionError(
                f"Invalid transition from {from_stage.value} to {to_stage.value}. "
                f"Valid targets: {[s.value for s in VALID_TRANSITIONS.get(from_stage, [])]}"
            )

        self.client.transition_model_version_stage(model_name, version, to_stage.value)

        record = TransitionRecord(
            model_name=model_name,
            version=version,
            from_stage=from_stage,
            to_stage=to_stage,
            timestamp=datetime.now(),
            user=user,
            comment=comment,
        )
        self._history.append(record)
        return record

    def get_stage(self, model_name: str, version: str) -> Stage:
        """Get the current stage of a model version."""
        mv = self.client.get_model_version(model_name, version)
        return Stage(mv.current_stage) if mv.current_stage else Stage.DEVELOPMENT

    def get_transition_history(
        self, model_name: str | None = None, limit: int = 50
    ) -> list[dict[str, Any]]:
        """Get stage transition history, optionally filtered by model name."""
        history = self._history
        if model_name:
            history = [r for r in history if r.model_name == model_name]
        return [
            {
                "model_name": r.model_name,
                "version": r.version,
                "from_stage": r.from_stage.value,
                "to_stage": r.to_stage.value,
                "timestamp": r.timestamp.isoformat(),
                "user": r.user,
                "comment": r.comment,
            }
            for r in sorted(history, key=lambda x: x.timestamp, reverse=True)[:limit]
        ]

    def get_models_by_stage(self, stage: Stage) -> list[dict[str, Any]]:
        """Get all model versions currently in a given stage."""
        versions = self.client.search_model_versions(f"current_stage='{stage.value}'")
        return [
            {"name": v.name, "version": v.version, "stage": v.current_stage, "source": v.source}
            for v in versions
        ]
