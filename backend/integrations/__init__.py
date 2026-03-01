"""Integration modules."""

from backend.integrations.git_integration import GitIntegration
from backend.integrations.notification_service import NotificationService

__all__ = ["GitIntegration", "NotificationService"]
