
from pathlib import Path

import joblib
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[4]

MODEL_PATH = (
    PROJECT_ROOT
    / "backend"
    / "app"
    / "ml"
    / "artifacts"
    / "degradation_model.joblib"
)

DATA_PATH = (
    PROJECT_ROOT
    / "backend"
    / "app"
    / "ml"
    / "artifacts"
    / "degradation_dataset.csv"
)

from pathlib import Path

import joblib
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[4]

MODEL_PATH = (
    PROJECT_ROOT
    / "backend"
    / "app"
    / "ml"
    / "artifacts"
    / "degradation_model.joblib"
)

DATA_PATH = (
    PROJECT_ROOT
    / "backend"
    / "app"
    / "ml"
    / "artifacts"
    / "degradation_dataset.csv"
)

FEATURE_COLUMNS = [
    "previous_f1",
    "previous_accuracy",
    "previous_recall",
    "previous_roc_auc",
    "previous_f1_change",
]


def explain_prediction():
    if not MODEL_PATH.exists():
        raise FileNotFoundError(
            f"Model not found: {MODEL_PATH}. Run train.py first."
        )

    if not DATA_PATH.exists():
        raise FileNotFoundError(f"Dataset not found: {DATA_PATH}")

    model = joblib.load(MODEL_PATH)
    df = pd.read_csv(DATA_PATH).sort_values("window").reset_index(drop=True)

    if df.empty:
        raise ValueError("Dataset is empty.")

    latest = df.iloc[[-1]]
    features = latest[FEATURE_COLUMNS]

    prediction = int(model.predict(features)[0])
    classifier = model.named_steps["classifier"]

    print("=== Degradation Prediction Explanation ===")
    print(f"Window: {latest.iloc[0]['window']}")
    print(f"Predicted class: {prediction}")
    print(
        "Interpretation: "
        + (
            "Potential degradation"
            if prediction == 1
            else "No degradation predicted"
        )
    )

    print("\nInput performance indicators:")
    for column in FEATURE_COLUMNS:
        print(f"{column}: {latest.iloc[0][column]}")

    print("\nRandom Forest feature importance:")
    importances = pd.Series(
        classifier.feature_importances_,
        index=FEATURE_COLUMNS,
    ).sort_values(ascending=False)

    for feature, importance in importances.items():
        print(f"{feature}: {importance:.4f}")

    print(
        "\nNote: Feature importance shows how the model uses features overall; "
        "it does not prove the cause of this individual prediction."
    )
    print(
        "This is an experimental prototype with very few time windows. "
        "Do not use it as a production alert."
    )


if __name__ == "__main__":
    explain_prediction()



def explain_prediction():
    if not MODEL_PATH.exists():
        raise FileNotFoundError(
            f"Model not found: {MODEL_PATH}. Run train.py first."
        )

    if not DATA_PATH.exists():
        raise FileNotFoundError(f"Dataset not found: {DATA_PATH}")

    model = joblib.load(MODEL_PATH)
    df = pd.read_csv(DATA_PATH).sort_values("window").reset_index(drop=True)

    if df.empty:
        raise ValueError("Dataset is empty.")

    latest = df.iloc[[-1]]
    features = latest[FEATURE_COLUMNS]

    prediction = int(model.predict(features)[0])
    classifier = model.named_steps["classifier"]

    print("=== Degradation Prediction Explanation ===")
    print(f"Window: {latest.iloc[0]['window']}")
    print(f"Predicted class: {prediction}")
    print(
        "Interpretation: "
        + (
            "Potential degradation"
            if prediction == 1
            else "No degradation predicted"
        )
    )

    print("\nInput performance indicators:")
    for column in FEATURE_COLUMNS:
        print(f"{column}: {latest.iloc[0][column]}")

    print("\nRandom Forest feature importance:")
    importances = pd.Series(
        classifier.feature_importances_,
        index=FEATURE_COLUMNS,
    ).sort_values(ascending=False)

    for feature, importance in importances.items():
        print(f"{feature}: {importance:.4f}")

    print(
        "\nNote: Feature importance shows how the model uses features overall; "
        "it does not prove the cause of this individual prediction."
    )
    print(
        "This is an experimental prototype with very few time windows. "
        "Do not use it as a production alert."
    )


if __name__ == "__main__":
    explain_prediction()
