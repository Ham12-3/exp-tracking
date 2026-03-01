"""Example: Basic experiment tracking with MLFlow Hub."""

import random
from backend.tracking import ExperimentTracker, MetricLogger
from mlflow.tracking import MlflowClient


def main():
    tracker = ExperimentTracker("http://localhost:5000")
    client = MlflowClient("http://localhost:5000")
    metric_logger = MetricLogger(client)

    # Create experiment
    exp_id = tracker.create_experiment(
        "fraud-detection-lstm",
        tags={"team": "ml-platform", "task": "classification"},
    )
    print(f"Created experiment: {exp_id}")

    # Create a run
    run = tracker.create_run(exp_id, run_name="baseline-run")
    print(f"Created run: {run.run_id}")

    # Log parameters
    tracker.log_params(run.run_id, {
        "learning_rate": "0.001",
        "epochs": "50",
        "batch_size": "32",
        "optimizer": "Adam",
        "model_type": "LSTM",
    })

    # Simulate training epochs with metrics
    for epoch in range(50):
        accuracy = 0.5 + 0.4 * (1 - 0.95**epoch) + random.uniform(-0.01, 0.01)
        loss = 0.5 * (0.95**epoch) + random.uniform(-0.01, 0.01)
        f1 = accuracy * 0.95 + random.uniform(-0.005, 0.005)

        metric_logger.log_metrics(run.run_id, {
            "accuracy": round(accuracy, 4),
            "loss": round(max(loss, 0.01), 4),
            "f1_score": round(min(f1, 0.99), 4),
        }, step=epoch)

        if metric_logger.track_best(run.run_id, "accuracy", accuracy):
            print(f"  Epoch {epoch}: New best accuracy = {accuracy:.4f}")

    # End run
    tracker.end_run(run.run_id)
    print("Run completed!")

    # Get summary
    summary = metric_logger.get_metric_summary(run.run_id, "accuracy")
    print(f"Accuracy summary: min={summary.min_value:.4f}, max={summary.max_value:.4f}, avg={summary.avg_value:.4f}")


if __name__ == "__main__":
    main()
