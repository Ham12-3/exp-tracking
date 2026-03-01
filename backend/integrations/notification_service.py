"""Notification service for MLFlow Hub events."""

from __future__ import annotations

import json
import logging
from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import Any

import urllib.request

logger = logging.getLogger(__name__)


class NotificationType(str, Enum):
    APPROVAL_REQUEST = "approval_request"
    STAGE_CHANGE = "stage_change"
    EXPERIMENT_COMPLETE = "experiment_complete"
    MODEL_REGISTERED = "model_registered"


@dataclass
class Notification:
    id: str
    type: NotificationType
    title: str
    message: str
    timestamp: datetime = field(default_factory=datetime.now)
    read: bool = False
    metadata: dict[str, Any] = field(default_factory=dict)


class NotificationService:
    """Multi-channel notification service."""

    def __init__(self, webhook_url: str | None = None) -> None:
        self.webhook_url = webhook_url
        self._history: list[Notification] = []
        self._counter = 0

    def send_notification(
        self,
        ntype: NotificationType,
        title: str,
        message: str,
        metadata: dict[str, Any] | None = None,
    ) -> Notification:
        """Send a notification through all configured channels."""
        self._counter += 1
        notification = Notification(
            id=f"notif-{self._counter:04d}",
            type=ntype,
            title=title,
            message=message,
            metadata=metadata or {},
        )
        self._history.append(notification)

        # Console channel
        logger.info(f"[{ntype.value}] {title}: {message}")

        # Webhook channel
        if self.webhook_url:
            self._send_webhook(notification)

        return notification

    def notify_approval_request(
        self, model_name: str, version: str, requester: str, to_stage: str
    ) -> Notification:
        """Send notification for a new approval request."""
        return self.send_notification(
            NotificationType.APPROVAL_REQUEST,
            f"Approval Required: {model_name} v{version}",
            f"{requester} requested promotion to {to_stage}",
            {"model_name": model_name, "version": version, "requester": requester, "to_stage": to_stage},
        )

    def notify_stage_change(
        self, model_name: str, version: str, from_stage: str, to_stage: str
    ) -> Notification:
        """Send notification for a stage change."""
        return self.send_notification(
            NotificationType.STAGE_CHANGE,
            f"Stage Change: {model_name} v{version}",
            f"Moved from {from_stage} to {to_stage}",
            {"model_name": model_name, "version": version, "from_stage": from_stage, "to_stage": to_stage},
        )

    def notify_experiment_complete(
        self, experiment_name: str, run_id: str, status: str, metrics: dict[str, float] | None = None
    ) -> Notification:
        """Send notification when an experiment run completes."""
        return self.send_notification(
            NotificationType.EXPERIMENT_COMPLETE,
            f"Experiment Complete: {experiment_name}",
            f"Run {run_id[:8]} finished with status: {status}",
            {"experiment_name": experiment_name, "run_id": run_id, "status": status, "metrics": metrics or {}},
        )

    def get_notifications(self, limit: int = 50, unread_only: bool = False) -> list[dict[str, Any]]:
        """Get notification history."""
        notifications = self._history
        if unread_only:
            notifications = [n for n in notifications if not n.read]
        return [
            {
                "id": n.id,
                "type": n.type.value,
                "title": n.title,
                "message": n.message,
                "timestamp": n.timestamp.isoformat(),
                "read": n.read,
            }
            for n in sorted(notifications, key=lambda x: x.timestamp, reverse=True)[:limit]
        ]

    def mark_read(self, notification_id: str) -> None:
        """Mark a notification as read."""
        for n in self._history:
            if n.id == notification_id:
                n.read = True
                return

    def _send_webhook(self, notification: Notification) -> None:
        """Send notification via webhook."""
        try:
            data = json.dumps({
                "type": notification.type.value,
                "title": notification.title,
                "message": notification.message,
                "timestamp": notification.timestamp.isoformat(),
            }).encode()
            req = urllib.request.Request(
                self.webhook_url,
                data=data,
                headers={"Content-Type": "application/json"},
            )
            urllib.request.urlopen(req, timeout=5)
        except Exception as e:
            logger.warning(f"Webhook delivery failed: {e}")
