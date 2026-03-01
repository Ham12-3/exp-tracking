"""Model comparison and reporting."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from mlflow.tracking import MlflowClient


@dataclass
class MetricDiff:
    metric: str
    value_a: float
    value_b: float
    absolute_diff: float
    percentage_diff: float
    improved: bool


@dataclass
class ParamDiff:
    param: str
    value_a: str
    value_b: str
    changed: bool


@dataclass
class ComparisonResult:
    model_a: str
    model_b: str
    metric_diffs: list[MetricDiff] = field(default_factory=list)
    param_diffs: list[ParamDiff] = field(default_factory=list)
    recommendation: str = ""
    recommended_model: str = ""


class ComparisonReport:
    """Generates comparison reports between model versions."""

    def __init__(self, client: MlflowClient) -> None:
        self.client = client

    def compare_runs(
        self,
        run_id_a: str,
        run_id_b: str,
        higher_is_better: dict[str, bool] | None = None,
    ) -> ComparisonResult:
        """Compare two runs and generate a diff report."""
        run_a = self.client.get_run(run_id_a)
        run_b = self.client.get_run(run_id_b)
        hib = higher_is_better or {}

        metric_diffs = self._compare_metrics(
            dict(run_a.data.metrics), dict(run_b.data.metrics), hib
        )
        param_diffs = self._compare_params(
            dict(run_a.data.params), dict(run_b.data.params)
        )

        recommendation, recommended = self._generate_recommendation(
            run_id_a, run_id_b, metric_diffs
        )

        return ComparisonResult(
            model_a=run_id_a,
            model_b=run_id_b,
            metric_diffs=metric_diffs,
            param_diffs=param_diffs,
            recommendation=recommendation,
            recommended_model=recommended,
        )

    def compare_model_versions(
        self,
        model_name: str,
        version_a: str,
        version_b: str,
        higher_is_better: dict[str, bool] | None = None,
    ) -> ComparisonResult:
        """Compare two versions of a registered model."""
        mv_a = self.client.get_model_version(model_name, version_a)
        mv_b = self.client.get_model_version(model_name, version_b)

        run_id_a = mv_a.run_id
        run_id_b = mv_b.run_id

        if not run_id_a or not run_id_b:
            return ComparisonResult(
                model_a=f"{model_name}/v{version_a}",
                model_b=f"{model_name}/v{version_b}",
                recommendation="Cannot compare: missing run IDs",
            )

        result = self.compare_runs(run_id_a, run_id_b, higher_is_better)
        result.model_a = f"{model_name}/v{version_a}"
        result.model_b = f"{model_name}/v{version_b}"
        return result

    def generate_report(self, result: ComparisonResult) -> dict[str, Any]:
        """Generate a structured report from a comparison result."""
        return {
            "model_a": result.model_a,
            "model_b": result.model_b,
            "metrics": [
                {
                    "metric": d.metric,
                    "value_a": d.value_a,
                    "value_b": d.value_b,
                    "diff": d.absolute_diff,
                    "pct_diff": round(d.percentage_diff, 2),
                    "improved": d.improved,
                }
                for d in result.metric_diffs
            ],
            "params": [
                {
                    "param": d.param,
                    "value_a": d.value_a,
                    "value_b": d.value_b,
                    "changed": d.changed,
                }
                for d in result.param_diffs
            ],
            "recommendation": result.recommendation,
            "recommended_model": result.recommended_model,
            "summary": {
                "total_metrics": len(result.metric_diffs),
                "improved_metrics": sum(1 for d in result.metric_diffs if d.improved),
                "degraded_metrics": sum(1 for d in result.metric_diffs if not d.improved and d.absolute_diff != 0),
                "changed_params": sum(1 for d in result.param_diffs if d.changed),
            },
        }

    def _compare_metrics(
        self,
        metrics_a: dict[str, float],
        metrics_b: dict[str, float],
        higher_is_better: dict[str, bool],
    ) -> list[MetricDiff]:
        all_keys = sorted(set(metrics_a) | set(metrics_b))
        diffs = []
        for key in all_keys:
            val_a = metrics_a.get(key, 0.0)
            val_b = metrics_b.get(key, 0.0)
            abs_diff = val_b - val_a
            pct_diff = (abs_diff / val_a * 100) if val_a != 0 else 0.0
            hib = higher_is_better.get(key, True)
            improved = abs_diff > 0 if hib else abs_diff < 0
            diffs.append(MetricDiff(
                metric=key, value_a=val_a, value_b=val_b,
                absolute_diff=abs_diff, percentage_diff=pct_diff, improved=improved,
            ))
        return diffs

    def _compare_params(
        self, params_a: dict[str, str], params_b: dict[str, str]
    ) -> list[ParamDiff]:
        all_keys = sorted(set(params_a) | set(params_b))
        return [
            ParamDiff(
                param=key,
                value_a=params_a.get(key, "N/A"),
                value_b=params_b.get(key, "N/A"),
                changed=params_a.get(key) != params_b.get(key),
            )
            for key in all_keys
        ]

    def _generate_recommendation(
        self, model_a: str, model_b: str, diffs: list[MetricDiff]
    ) -> tuple[str, str]:
        if not diffs:
            return "No metrics to compare", ""
        improved = sum(1 for d in diffs if d.improved)
        total = len(diffs)
        if improved > total / 2:
            return (
                f"Model B is recommended: {improved}/{total} metrics improved",
                model_b,
            )
        elif improved < total / 2:
            return (
                f"Model A is recommended: {total - improved}/{total} metrics are better",
                model_a,
            )
        return "Models are comparable, manual review recommended", ""
