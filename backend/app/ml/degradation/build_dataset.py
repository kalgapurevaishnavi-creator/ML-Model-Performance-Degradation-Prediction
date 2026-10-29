
from pathlib import Path

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[4]

ARTIFACTS_DIR = (
    PROJECT_ROOT
    / "backend"
    / "app"
    / "ml"
    / "artifacts"
)

DATA_PATH = ARTIFACTS_DIR / "degradation_labels.csv"
OUTPUT_PATH = ARTIFACTS_DIR / "degradation_dataset.csv"


FEATURE_COLUMNS = [
    "previous_f1",
    "previous_accuracy",
    "previous_recall",
    "previous_roc_auc",
    "previous_f1_change",
]


def build_dataset():
    if not DATA_PATH.exists():
        raise FileNotFoundError(
            f"Labels file not found: {DATA_PATH}"
        )

    df = pd.read_csv(DATA_PATH)

    required_columns = {
        "window",
        "f1",
        "accuracy",
        "recall",
        "roc_auc",
        "degradation_label",
    }

    missing = required_columns - set(df.columns)

    if missing:
        raise ValueError(
            f"Missing columns: {sorted(missing)}"
        )

    df["window"] = pd.to_datetime(df["window"])
    df = df.sort_values("window").reset_index(drop=True)

    # Features use only performance information available
    # before the current window.
    df["f1_change"] = df["f1"].diff()

    df["previous_f1"] = df["f1"].shift(1)
    df["previous_accuracy"] = df["accuracy"].shift(1)
    df["previous_recall"] = df["recall"].shift(1)
    df["previous_roc_auc"] = df["roc_auc"].shift(1)

    # Previous change, not the current window's F1 change.
    df["previous_f1_change"] = df["f1_change"].shift(1)

    df = df.dropna(
        subset=[
            "degradation_label",
            *FEATURE_COLUMNS,
        ]
    ).copy()

    df["degradation_label"] = (
        df["degradation_label"].astype(int)
    )

    OUTPUT_PATH.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    df.to_csv(OUTPUT_PATH, index=False)

    print("Dataset created successfully!")
    print(f"Shape: {df.shape}")
    print(f"Saved to: {OUTPUT_PATH}")
    print("\nFeatures:")
    print(FEATURE_COLUMNS)
    print("\nLabel distribution:")
    print(
        df["degradation_label"]
        .value_counts()
        .sort_index()
    )


if __name__ == "__main__":
    build_dataset()
