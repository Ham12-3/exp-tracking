"""Configuration management for MLFlow Hub."""

from __future__ import annotations

from pydantic import Field
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    model_config = {"env_prefix": "MLFLOW_HUB_"}

    # MLflow connection
    tracking_uri: str = Field(default="http://localhost:5000", description="MLflow tracking server URI")
    artifact_store: str = Field(default="./mlruns/artifacts", description="Artifact storage location")
    backend_store: str = Field(default="sqlite:///mlflow.db", description="Backend store URI")
    default_experiment: str = Field(default="Default", description="Default experiment name")

    # API settings
    api_host: str = "0.0.0.0"
    api_port: int = 8000
    cors_origins: list[str] = ["http://localhost:5173", "http://localhost:3000"]

    # Notifications
    notifications_enabled: bool = True
    webhook_url: str | None = None
    email_smtp_host: str | None = None
    email_smtp_port: int = 587

    # Git integration
    git_auto_tag: bool = True
    git_repo_path: str = "."


settings = Settings()
