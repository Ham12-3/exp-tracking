"""Tests for the approval workflow module."""

import pytest
from backend.registry.approval_workflow import ApprovalWorkflow, ApprovalStatus


@pytest.fixture
def workflow():
    return ApprovalWorkflow(auto_approve_thresholds={"accuracy": 0.95, "f1_score": 0.90})


def test_create_approval_request(workflow: ApprovalWorkflow):
    req = workflow.request_approval(
        model_name="test-model",
        version="1.0",
        from_stage="Development",
        to_stage="Staging",
        requester="tester",
        metrics={"accuracy": 0.90},
    )
    assert req.status == ApprovalStatus.PENDING
    assert req.model_name == "test-model"


def test_auto_approval(workflow: ApprovalWorkflow):
    req = workflow.request_approval(
        model_name="great-model",
        version="2.0",
        from_stage="Staging",
        to_stage="Production",
        requester="tester",
        metrics={"accuracy": 0.97, "f1_score": 0.95},
    )
    assert req.auto_eligible is True
    assert req.status == ApprovalStatus.APPROVED


def test_approve_request(workflow: ApprovalWorkflow):
    req = workflow.request_approval(
        model_name="model-a", version="1.0",
        from_stage="Dev", to_stage="Staging", requester="user1",
    )
    decision = workflow.approve(req.id, "reviewer1", "Approved!")
    assert decision.status == ApprovalStatus.APPROVED


def test_reject_request(workflow: ApprovalWorkflow):
    req = workflow.request_approval(
        model_name="model-b", version="1.0",
        from_stage="Dev", to_stage="Staging", requester="user1",
    )
    decision = workflow.reject(req.id, "reviewer1", "Needs improvement")
    assert decision.status == ApprovalStatus.REJECTED


def test_cannot_approve_twice(workflow: ApprovalWorkflow):
    req = workflow.request_approval(
        model_name="model-c", version="1.0",
        from_stage="Dev", to_stage="Staging", requester="user1",
    )
    workflow.approve(req.id, "reviewer1")
    with pytest.raises(ValueError):
        workflow.approve(req.id, "reviewer2")


def test_get_pending_approvals(workflow: ApprovalWorkflow):
    workflow.request_approval(model_name="m1", version="1", from_stage="Dev", to_stage="Staging", requester="u1")
    workflow.request_approval(model_name="m2", version="1", from_stage="Dev", to_stage="Staging", requester="u1")
    pending = workflow.get_pending_approvals()
    assert len(pending) >= 2


def test_approval_history(workflow: ApprovalWorkflow):
    req = workflow.request_approval(model_name="m1", version="1", from_stage="Dev", to_stage="Staging", requester="u1")
    workflow.approve(req.id, "reviewer")
    history = workflow.get_approval_history()
    assert len(history) >= 1
    assert history[0]["status"] == "approved"
