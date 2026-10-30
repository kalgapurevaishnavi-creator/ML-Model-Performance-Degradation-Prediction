from pathlib import Path

from fastapi import APIRouter, HTTPException

router = APIRouter()

ARTIFACTS_DIR = (
    Path(__file__).resolve().parents[3]
    / "ml"
    / "artifacts"
)

METRICS_FILE = ARTIFACTS_DIR / "degradation_model_metrics.json"


@router.get("/metrics")
def get_degradation_metrics():
    import json

    if not METRICS_FILE.exists():
        raise HTTPException(
            status_code=404,
            detail="Degradation model metrics file not found",
        )

    try:
        with METRICS_FILE.open("r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        raise HTTPException(
            status_code=500,
            detail="Unable to read degradation model metrics",
        )
import joblib
import pandas as pd
from fastapi import HTTPException

MODEL_FILE = ARTIFACTS_DIR / "degradation_model.joblib"
DATASET_FILE = ARTIFACTS_DIR / "degradation_dataset.csv"

FEATURE_COLUMNS = [
    "previous_f1",
    "previous_accuracy",
    "previous_recall",
    "previous_roc_auc",
    "previous_f1_change",
]


@router.get("/predict")
def predict_degradation_api():
    if not MODEL_FILE.exists():
        raise HTTPException(
            status_code=404,
            detail="Trained degradation model not found",
        )

    if not DATASET_FILE.exists():
        raise HTTPException(
            status_code=404,
            detail="Degradation dataset not found",
        )

    try:
        model = joblib.load(MODEL_FILE)
        df = pd.read_csv(DATASET_FILE)
        df = df.sort_values("window").reset_index(drop=True)

        if df.empty:
            raise HTTPException(
                status_code=404,
                detail="Degradation dataset is empty",
            )

        missing = set(FEATURE_COLUMNS) - set(df.columns)
        if missing:
            raise HTTPException(
                status_code=500,
                detail=f"Missing features: {sorted(missing)}",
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

        return {
            "window": str(latest.iloc[0]["window"]),
            "predicted_class": prediction,
            "prediction": (
                "Potential degradation detected"
                if prediction == 1
                else "No degradation predicted"
            ),
            "estimated_probability": probability,
            "warning": (
                "Experimental prototype only. "
                "Very few labelled windows are available; "
                "prediction is not reliable for production."
            ),
        }

    except HTTPException:
        raise
    except (OSError, ValueError, KeyError, AttributeError) as exc:
        raise HTTPException(
            status_code=500,
            detail=f"Prediction failed: {exc}",
        )