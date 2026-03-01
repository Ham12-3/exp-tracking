"""Artifact management for experiment runs."""

from __future__ import annotations

import os
import shutil
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from mlflow.tracking import MlflowClient


@dataclass
class ArtifactInfo:
    path: str
    file_size: int | None
    is_dir: bool


class ArtifactStore:
    """Manages artifact storage and retrieval for experiment runs."""

    def __init__(self, client: MlflowClient) -> None:
        self.client = client

    def log_artifact(self, run_id: str, local_path: str, artifact_path: str | None = None) -> None:
        """Log a single file as an artifact."""
        if not os.path.exists(local_path):
            raise FileNotFoundError(f"Artifact not found: {local_path}")
        self.client.log_artifact(run_id, local_path, artifact_path)

    def log_artifacts(self, run_id: str, local_dir: str, artifact_path: str | None = None) -> None:
        """Log all files in a directory as artifacts."""
        if not os.path.isdir(local_dir):
            raise NotADirectoryError(f"Not a directory: {local_dir}")
        self.client.log_artifacts(run_id, local_dir, artifact_path)

    def download_artifact(self, run_id: str, artifact_path: str, dst_path: str | None = None) -> str:
        """Download an artifact and return the local path."""
        return self.client.download_artifacts(run_id, artifact_path, dst_path)

    def list_artifacts(self, run_id: str, path: str | None = None) -> list[ArtifactInfo]:
        """List artifacts for a run."""
        artifacts = self.client.list_artifacts(run_id, path)
        return [
            ArtifactInfo(path=a.path, file_size=a.file_size, is_dir=a.is_dir)
            for a in artifacts
        ]

    def delete_artifact(self, run_id: str, artifact_path: str) -> None:
        """Delete an artifact by removing it from the local artifact store."""
        run = self.client.get_run(run_id)
        artifact_uri = run.info.artifact_uri or ""
        if artifact_uri.startswith("file://"):
            artifact_uri = artifact_uri[7:]
        full_path = Path(artifact_uri) / artifact_path
        if full_path.is_file():
            full_path.unlink()
        elif full_path.is_dir():
            shutil.rmtree(full_path)

    def log_dict(self, run_id: str, data: dict[str, Any], artifact_file: str) -> None:
        """Log a dictionary as a JSON artifact."""
        import json
        import tempfile

        with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as f:
            json.dump(data, f, indent=2, default=str)
            tmp_path = f.name
        try:
            self.client.log_artifact(run_id, tmp_path, os.path.dirname(artifact_file) or None)
        finally:
            os.unlink(tmp_path)

    def log_text(self, run_id: str, text: str, artifact_file: str) -> None:
        """Log text content as an artifact."""
        import tempfile

        with tempfile.NamedTemporaryFile(mode="w", suffix=".txt", delete=False) as f:
            f.write(text)
            tmp_path = f.name
        try:
            self.client.log_artifact(run_id, tmp_path, os.path.dirname(artifact_file) or None)
        finally:
            os.unlink(tmp_path)
