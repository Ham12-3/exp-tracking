"""Advanced metric logging with aggregation helpers."""

from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass, field
from datetime import datetime
from typing import Any

from mlflow.tracking import MlflowClient


@dataclass
class MetricRecord:
    key: str
    value: float
    step: int
    timestamp: datetime


@dataclass
class MetricSummary:
    key: str
    min_value: float
    max_value: float
    avg_value: float
    latest_value: float
    best_value: float
    total_steps: int


class MetricLogger:
    """Advanced metric logging with aggregation and history tracking."""

    def __init__(self, client: MlflowClient) -> None:
        self.client = client
        self._history: dict[str, list[MetricRecord]] = defaultdict(list)
        self._best: dict[str, tuple[float, bool]] = {}  # key -> (value, higher_is_better)

    def log_metric(
        self, run_id: str, key: str, value: float, step: int = 0, timestamp: int | None = None
    ) -> None:
        """Log a metric value with optional step and timestamp."""
        ts = timestamp or int(datetime.now().timestamp() * 1000)
        self.client.log_metric(run_id, key, value, timestamp=ts, step=step)
        self._history[f"{run_id}:{key}"].append(
            MetricRecord(key=key, value=value, step=step, timestamp=datetime.fromtimestamp(ts / 1000))
        )

    def log_metrics(self, run_id: str, metrics: dict[str, float], step: int = 0) -> None:
        """Log multiple metrics at once."""
        for key, value in metrics.items():
            self.log_metric(run_id, key, value, step=step)

    def log_batch_metrics(
        self, run_id: str, metric_series: dict[str, list[float]], start_step: int = 0
    ) -> None:
        """Log a batch of metric series (e.g., epoch-level metrics)."""
        for key, values in metric_series.items():
            for i, value in enumerate(values):
                self.log_metric(run_id, key, value, step=start_step + i)

    def get_metric_history(self, run_id: str, key: str) -> list[dict[str, Any]]:
        """Get the full history of a metric for a run."""
        history = self.client.get_metric_history(run_id, key)
        return [
            {"key": m.key, "value": m.value, "step": m.step, "timestamp": m.timestamp}
            for m in history
        ]

    def get_metric_summary(self, run_id: str, key: str) -> MetricSummary:
        """Get summary statistics for a metric."""
        history = self.client.get_metric_history(run_id, key)
        values = [m.value for m in history]
        if not values:
            return MetricSummary(key=key, min_value=0, max_value=0, avg_value=0, latest_value=0, best_value=0, total_steps=0)
        return MetricSummary(
            key=key,
            min_value=min(values),
            max_value=max(values),
            avg_value=sum(values) / len(values),
            latest_value=values[-1],
            best_value=max(values),
            total_steps=len(values),
        )

    def moving_average(self, run_id: str, key: str, window: int = 5) -> list[float]:
        """Calculate moving average of a metric."""
        history = self.client.get_metric_history(run_id, key)
        values = [m.value for m in history]
        if len(values) < window:
            return values
        result = []
        for i in range(len(values) - window + 1):
            result.append(sum(values[i : i + window]) / window)
        return result

    def track_best(self, run_id: str, key: str, value: float, higher_is_better: bool = True) -> bool:
        """Track and return whether this is the best value seen so far."""
        cache_key = f"{run_id}:{key}"
        if cache_key not in self._best:
            self._best[cache_key] = (value, higher_is_better)
            return True
        current_best, _ = self._best[cache_key]
        is_better = value > current_best if higher_is_better else value < current_best
        if is_better:
            self._best[cache_key] = (value, higher_is_better)
        return is_better
