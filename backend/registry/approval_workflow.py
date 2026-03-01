"""Approval workflow for model stage transitions."""

from __future__ import annotations

import uuid
from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import Any


class ApprovalStatus(str, Enum):
    PENDING = "pending"
    APPROVED = "approved"
    REJECTED = "rejected"


@dataclass
class ApprovalRequest:
    id: str
    model_name: str
    version: str
    from_stage: str
    to_stage: str
    requester: str
    status: ApprovalStatus = ApprovalStatus.PENDING
    created_at: datetime = field(default_factory=datetime.now)
    metrics: dict[str, float] = field(default_factory=dict)
    comparison_notes: str = ""
    auto_eligible: bool = False


@dataclass
class ApprovalDecision:
    request_id: str
    approver: str
    status: ApprovalStatus
    comment: str = ""
    decided_at: datetime = field(default_factory=datetime.now)


class ApprovalWorkflow:
    """Manages approval requests for model stage transitions."""

    def __init__(self, auto_approve_thresholds: dict[str, float] | None = None) -> None:
        self._requests: dict[str, ApprovalRequest] = {}
        self._decisions: list[ApprovalDecision] = []
        self.auto_approve_thresholds = auto_approve_thresholds or {
            "accuracy": 0.95,
            "f1_score": 0.90,
        }

    def request_approval(
        self,
        model_name: str,
        version: str,
        from_stage: str,
        to_stage: str,
        requester: str,
        metrics: dict[str, float] | None = None,
        comparison_notes: str = "",
    ) -> ApprovalRequest:
        """Create a new approval request."""
        request_id = str(uuid.uuid4())[:8]
        auto_eligible = self._check_auto_approval(metrics or {})

        request = ApprovalRequest(
            id=request_id,
            model_name=model_name,
            version=version,
            from_stage=from_stage,
            to_stage=to_stage,
            requester=requester,
            metrics=metrics or {},
            comparison_notes=comparison_notes,
            auto_eligible=auto_eligible,
        )
        self._requests[request_id] = request

        if auto_eligible:
            self.approve(request_id, "auto-approval-system", "Auto-approved: all metrics exceed thresholds")

        return request

    def approve(self, request_id: str, approver: str, comment: str = "") -> ApprovalDecision:
        """Approve a pending request."""
        request = self._get_request(request_id)
        if request.status != ApprovalStatus.PENDING:
            raise ValueError(f"Request {request_id} is already {request.status.value}")

        request.status = ApprovalStatus.APPROVED
        decision = ApprovalDecision(
            request_id=request_id, approver=approver, status=ApprovalStatus.APPROVED, comment=comment
        )
        self._decisions.append(decision)
        return decision

    def reject(self, request_id: str, approver: str, comment: str = "") -> ApprovalDecision:
        """Reject a pending request."""
        request = self._get_request(request_id)
        if request.status != ApprovalStatus.PENDING:
            raise ValueError(f"Request {request_id} is already {request.status.value}")

        request.status = ApprovalStatus.REJECTED
        decision = ApprovalDecision(
            request_id=request_id, approver=approver, status=ApprovalStatus.REJECTED, comment=comment
        )
        self._decisions.append(decision)
        return decision

    def get_pending_approvals(self) -> list[dict[str, Any]]:
        """Get all pending approval requests."""
        return [self._request_to_dict(r) for r in self._requests.values() if r.status == ApprovalStatus.PENDING]

    def get_approval_history(self, limit: int = 50) -> list[dict[str, Any]]:
        """Get recent approval decisions."""
        return [
            {
                "request_id": d.request_id,
                "model_name": self._requests[d.request_id].model_name if d.request_id in self._requests else "unknown",
                "approver": d.approver,
                "status": d.status.value,
                "comment": d.comment,
                "decided_at": d.decided_at.isoformat(),
            }
            for d in sorted(self._decisions, key=lambda x: x.decided_at, reverse=True)[:limit]
        ]

    def get_request(self, request_id: str) -> dict[str, Any]:
        """Get a specific approval request."""
        return self._request_to_dict(self._get_request(request_id))

    def _get_request(self, request_id: str) -> ApprovalRequest:
        if request_id not in self._requests:
            raise KeyError(f"Approval request '{request_id}' not found")
        return self._requests[request_id]

    def _check_auto_approval(self, metrics: dict[str, float]) -> bool:
        """Check if metrics meet auto-approval thresholds."""
        if not metrics or not self.auto_approve_thresholds:
            return False
        return all(
            metrics.get(key, 0) >= threshold
            for key, threshold in self.auto_approve_thresholds.items()
        )

    def _request_to_dict(self, r: ApprovalRequest) -> dict[str, Any]:
        return {
            "id": r.id,
            "model_name": r.model_name,
            "version": r.version,
            "from_stage": r.from_stage,
            "to_stage": r.to_stage,
            "requester": r.requester,
            "status": r.status.value,
            "created_at": r.created_at.isoformat(),
            "metrics": r.metrics,
            "comparison_notes": r.comparison_notes,
            "auto_eligible": r.auto_eligible,
        }
