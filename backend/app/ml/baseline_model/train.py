
from pathlib import Path

import joblib
import json
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    f1_score,
    precision_score,
    recall_score,
    roc_auc_score,
)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline

from backend.app.ml.data.preprocess_data import (
    build_preprocessor,
    load_data,
    prepare_features,
)


PROJECT_ROOT = Path(__file__).resolve().parents[4]
ARTIFACTS_DIR = PROJECT_ROOT / "backend" / "app" / "ml" / "artifacts"


def main():
    df = load_data()

    # Keep original data; remove only target-leakage columns
    X, y = prepare_features(df)

    # Chronological split: older bookings for training,
    # latest year for final testing
    train_mask = df["arrival_date_year"] < 2017
    test_mask = df["arrival_date_year"] == 2017

    X_train, y_train = X.loc[train_mask], y.loc[train_mask]
    X_test, y_test = X.loc[test_mask], y.loc[test_mask]

    model = Pipeline(
        steps=[
            ("preprocessor", build_preprocessor(X_train)),
            (
                "classifier",
                RandomForestClassifier(
                    n_estimators=200,
                    random_state=42,
                    class_weight="balanced",
                    n_jobs=-1,
                ),
            ),
        ]
    )

    print("Training baseline model...")
    model.fit(X_train, y_train)

    predictions = model.predict(X_test)
    probabilities = model.predict_proba(X_test)[:, 1]

    metrics = {
        "accuracy": accuracy_score(y_test, predictions),
        "precision": precision_score(y_test, predictions, zero_division=0),
        "recall": recall_score(y_test, predictions, zero_division=0),
        "f1": f1_score(y_test, predictions, zero_division=0),
        "roc_auc": roc_auc_score(y_test, probabilities),
    }


    ARTIFACTS_DIR.mkdir(parents=True, exist_ok=True)

    metrics_path = ARTIFACTS_DIR / "baseline_metrics.json"

    with open(metrics_path, "w", encoding="utf-8") as file:
        json.dump(metrics, file, indent=4)

    print(f"Metrics saved to: {metrics_path}")


    ARTIFACTS_DIR.mkdir(parents=True, exist_ok=True)
    model_path = ARTIFACTS_DIR / "baseline_model.joblib"
    joblib.dump(model, model_path)

    print("\nTest results (2017 bookings):")
    for name, value in metrics.items():
        print(f"{name}: {value:.4f}")

    print("\nClassification report:")
    print(classification_report(y_test, predictions, zero_division=0))
    print(f"Model saved to: {model_path}")


if __name__ == "__main__":
    main()
