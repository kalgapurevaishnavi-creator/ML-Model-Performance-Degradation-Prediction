
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
)


def calculate_performance(y_true, y_pred, y_probability=None):
    """Calculate classification model performance metrics."""

    metrics = {
        "accuracy": float(accuracy_score(y_true, y_pred)),
        "precision": float(
            precision_score(y_true, y_pred, zero_division=0)
        ),
        "recall": float(
            recall_score(y_true, y_pred, zero_division=0)
        ),
        "f1": float(f1_score(y_true, y_pred, zero_division=0)),
    }

    if y_probability is not None:
        metrics["roc_auc"] = float(
            roc_auc_score(y_true, y_probability)
        )

    return metrics

def detect_degradation(reference_metrics, current_metrics, threshold=0.05):
    """
    Detect performance degradation by comparing current F1
    with reference F1.
    """
    reference_f1 = reference_metrics["f1"]
    current_f1 = current_metrics["f1"]

    f1_drop = reference_f1 - current_f1

    return {
        "reference_f1": reference_f1,
        "current_f1": current_f1,
        "f1_drop": f1_drop,
        "degradation_detected": f1_drop >= threshold,
    }
