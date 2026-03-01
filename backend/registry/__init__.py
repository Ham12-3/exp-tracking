"""Model registry module."""

from backend.registry.approval_workflow import ApprovalWorkflow

# Lazy imports for modules that depend on mlflow
def __getattr__(name: str):
    if name == "ComparisonReport":
        from backend.registry.comparison_report import ComparisonReport
        return ComparisonReport
    if name == "ModelRegistry":
        from backend.registry.model_registry import ModelRegistry
        return ModelRegistry
    if name == "StageManager":
        from backend.registry.stage_manager import StageManager
        return StageManager
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")

__all__ = ["ModelRegistry", "StageManager", "ApprovalWorkflow", "ComparisonReport"]
