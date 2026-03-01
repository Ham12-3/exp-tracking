"""Example: Model registry and approval workflow."""

from backend.registry import ModelRegistry, StageManager, ApprovalWorkflow, ComparisonReport
from backend.registry.stage_manager import Stage
from mlflow.tracking import MlflowClient


def main():
    client = MlflowClient("http://localhost:5000")
    registry = ModelRegistry(client)
    stage_mgr = StageManager(client)
    approvals = ApprovalWorkflow(auto_approve_thresholds={"accuracy": 0.95, "f1_score": 0.90})

    # Register a model
    model = registry.register_model(
        name="fraud-detector",
        source="runs:/abc123/model",
        description="LSTM-based fraud detection model",
        tags={"framework": "pytorch", "team": "ml-platform"},
    )
    print(f"Registered model: {model['name']} v{model['version']}")

    # Request approval for stage transition
    request = approvals.request_approval(
        model_name="fraud-detector",
        version="2",
        from_stage="Development",
        to_stage="Staging",
        requester="Sarah Chen",
        metrics={"accuracy": 0.942, "f1_score": 0.91, "latency_ms": 45},
        comparison_notes="+1.8% accuracy vs previous version",
    )
    print(f"Approval request: {request.id} (auto_eligible={request.auto_eligible})")

    # Check pending approvals
    pending = approvals.get_pending_approvals()
    print(f"Pending approvals: {len(pending)}")

    # Approve the request
    if pending:
        decision = approvals.approve(pending[0]["id"], approver="James Wilson", comment="Metrics look good!")
        print(f"Decision: {decision.status.value}")

    # Transition the model stage
    try:
        record = stage_mgr.transition_stage(
            "fraud-detector", "2", Stage.STAGING, user="James Wilson", comment="Approved for staging"
        )
        print(f"Stage transition: {record.from_stage.value} → {record.to_stage.value}")
    except Exception as e:
        print(f"Transition skipped: {e}")

    # View history
    history = approvals.get_approval_history()
    print(f"Approval history: {len(history)} decisions")


if __name__ == "__main__":
    main()
