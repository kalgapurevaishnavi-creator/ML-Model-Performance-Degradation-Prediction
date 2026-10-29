
from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[4]
METRICS_PATH = (
    PROJECT_ROOT
    / "backend"
    / "app"
    / "ml"
    / "artifacts"
    / "window_performance.csv"
)
OUTPUT_PATH = (
    PROJECT_ROOT
    / "backend"
    / "app"
    / "ml"
    / "artifacts"
    / "degradation_labels.csv"
)


def generate_degradation_labels(
    metrics: pd.DataFrame,
    threshold: float = 0.05,
    future_windows: int = 3,
) -> pd.DataFrame:
    """Label a window if F1 drops by threshold in the next windows."""

    required = {"window", "f1"}
    missing = required - set(metrics.columns)
    if missing:
        raise ValueError(f"Missing columns: {sorted(missing)}")

    data = metrics.copy()
    data["window"] = pd.to_datetime(data["window"])
    data = data.sort_values("window").reset_index(drop=True)

    labels = []

    for i in range(len(data)):
        current_f1 = data.loc[i, "f1"]
        future_f1 = data.loc[
            i + 1 : i + future_windows, "f1"
        ]

        if future_f1.empty:
            labels.append(None)
            continue

        lowest_future_f1 = future_f1.min()
        f1_drop = current_f1 - lowest_future_f1

        labels.append(int(f1_drop >= threshold))

    data["degradation_label"] = pd.array(labels, dtype="Int64")
    return data


def main():
    if not METRICS_PATH.exists():
        raise FileNotFoundError(f"Metrics file not found: {METRICS_PATH}")

    metrics = pd.read_csv(METRICS_PATH)
    labelled = generate_degradation_labels(metrics)

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    labelled.to_csv(OUTPUT_PATH, index=False)

    print(labelled[["window", "f1", "degradation_label"]].to_string(index=False))
    print(f"\nSaved labels to: {OUTPUT_PATH}")
    print("\nLabel counts:")
    print(labelled["degradation_label"].value_counts(dropna=False))


if __name__ == "__main__":
    main()
