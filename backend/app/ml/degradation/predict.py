
from pathlib import Path

import joblib
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[4]

ARTIFACTS_DIR = (
    PROJECT_ROOT
    / "backend"
    / "app"
    / "ml"
    / "artifacts"
)

MODEL_PATH = ARTIFACTS_DIR / "degradation_model.joblib"
DATA_PATH = ARTIFACTS_DIR / "degradation_dataset.csv"

FEATURE_COLUMNS = [
    "previous_f1",
    "previous_accuracy",
    "previous_recall",
    "previous_roc_auc",
    "previous_f1_change",
]


def predict_degradation():
    if not MODEL_PATH.exists():
        raise FileNotFoundError(
            f"Trained model not found: {MODEL_PATH}. "
            "Run train.py first."
        )

    if not DATA_PATH.exists():
        raise FileNotFoundError(
            f"Dataset not found: {DATA_PATH}"
        )

    model = joblib.load(MODEL_PATH)

    df = pd.read_csv(DATA_PATH)
    df = df.sort_values("window").reset_index(drop=True)

    if df.empty:
        raise ValueError("The degradation dataset is empty.")

    missing = set(FEATURE_COLUMNS) - set(df.columns)

    if missing:
        raise ValueError(
            f"Missing prediction features: {sorted(missing)}. "
            "Run build_dataset.py first."
        )

    latest = df.iloc[[-1]]
    features = latest[FEATURE_COLUMNS]

    prediction = int(model.predict(features)[0])

    probability = None

    if hasattr(model, "predict_proba"):
        probabilities = model.predict_proba(features)[0]
        classifier = model.named_steps["classifier"]
        classes = list(classifier.classes_)

        if 1 in classes:
            probability = float(
                probabilities[classes.index(1)]
            )

    label = (
        "Potential degradation detected"
        if prediction == 1
        else "No degradation predicted"
    )

    print(f"Latest window: {latest.iloc[0]['window']}")
    print(f"Prediction: {label}")
    print(f"Predicted class: {prediction}")

    if probability is not None:
        print(
            f"Estimated degradation probability: "
            f"{probability:.2%}"
        )

    print(
        "\nNote: This is an experimental prototype. "
        "Only five labelled windows are available, "
        "so the prediction and probability are not reliable "
        "production alerts."
    )


if __name__ == "__main__":
    predict_degradation()
