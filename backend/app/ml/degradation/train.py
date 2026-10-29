
from pathlib import Path
import json

import joblib
import pandas as pd

from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    f1_score,
    precision_score,
    recall_score,
)
from sklearn.pipeline import Pipeline

PROJECT_ROOT = Path(__file__).resolve().parents[4]

ARTIFACTS_DIR = (
    PROJECT_ROOT
    / "backend"
    / "app"
    / "ml"
    / "artifacts"
)

DATA_PATH = ARTIFACTS_DIR / "degradation_dataset.csv"
MODEL_PATH = ARTIFACTS_DIR / "degradation_model.joblib"
METRICS_PATH = ARTIFACTS_DIR / "degradation_model_metrics.json"

FEATURE_COLUMNS = [
    "previous_f1",
    "previous_accuracy",
    "previous_recall",
    "previous_roc_auc",
    "previous_f1_change",
]

TARGET_COLUMN = "degradation_label"


def train_model():
    if not DATA_PATH.exists():
        raise FileNotFoundError(
            f"Dataset not found: {DATA_PATH}"
        )

    df = pd.read_csv(DATA_PATH)
    df = df.sort_values("window").reset_index(drop=True)

    missing_columns = (
        set(FEATURE_COLUMNS + [TARGET_COLUMN, "window"])
        - set(df.columns)
    )

    if missing_columns:
        raise ValueError(
            f"Missing columns in dataset: {sorted(missing_columns)}. "
            "Run build_dataset.py first."
        )

    split_index = int(len(df) * 0.8)

    if split_index < 2 or len(df) - split_index < 1:
        raise ValueError(
            "Not enough rows to train and evaluate the model."
        )

    train_df = df.iloc[:split_index]
    test_df = df.iloc[split_index:]

    X_train = train_df[FEATURE_COLUMNS]
    y_train = train_df[TARGET_COLUMN].astype(int)

    X_test = test_df[FEATURE_COLUMNS]
    y_test = test_df[TARGET_COLUMN].astype(int)

    if y_train.nunique() < 2:
        raise ValueError(
            "Training data contains only one class. "
            "More labelled windows are needed."
        )

    model = Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        (
            "classifier",
            RandomForestClassifier(
                n_estimators=100,
                class_weight="balanced",
                random_state=42,
            ),
        ),
    ])

    model.fit(X_train, y_train)
    predictions = model.predict(X_test)

    metrics = {
        "accuracy": float(
            accuracy_score(y_test, predictions)
        ),
        "precision": float(
            precision_score(
                y_test, predictions, zero_division=0
            )
        ),
        "recall": float(
            recall_score(
                y_test, predictions, zero_division=0
            )
        ),
        "f1": float(
            f1_score(
                y_test, predictions, zero_division=0
            )
        ),
        "train_rows": int(len(train_df)),
        "test_rows": int(len(test_df)),
        "feature_columns": FEATURE_COLUMNS,
        "warning": (
            "Prototype only: very small dataset. "
            "Metrics are not reliable for judging "
            "real-world degradation prediction."
        ),
    }

    ARTIFACTS_DIR.mkdir(
        parents=True,
        exist_ok=True,
    )

    joblib.dump(model, MODEL_PATH)

    with open(
        METRICS_PATH,
        "w",
        encoding="utf-8",
    ) as file:
        json.dump(metrics, file, indent=4)

    print("Degradation model training completed.")
    print(f"Model saved: {MODEL_PATH}")
    print(f"Metrics saved: {METRICS_PATH}")
    print("\nMetrics:")
    print(json.dumps(metrics, indent=4))
    print("\nClassification report:")
    print(
        classification_report(
            y_test,
            predictions,
            zero_division=0,
        )
    )


if __name__ == "__main__":
    train_model()
