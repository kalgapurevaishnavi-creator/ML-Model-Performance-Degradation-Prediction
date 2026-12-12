from pathlib import Path

import joblib
import pandas as pd
from fastapi import APIRouter, HTTPException

router = APIRouter()

ARTIFACTS_DIR = (
    Path(__file__).resolve().parents[3]
    / "ml"
    / "artifacts"
)

MODEL_FILE = ARTIFACTS_DIR / "degradation_model.joblib"
DATA_FILE = ARTIFACTS_DIR / "degradation_dataset.csv"

FEATURE_COLUMNS = [
    "previous_f1",
    "previous_accuracy",
    "previous_recall",
    "previous_roc_auc",
    "previous_f1_change",
]


@router.get("/")
def predict_degradation():

    if not MODEL_FILE.exists() or not DATA_FILE.exists():
        raise HTTPException(
            status_code=404,
            detail="Degradation model or dataset not found."
        )

    try:
        model = joblib.load(MODEL_FILE)
        df = pd.read_csv(DATA_FILE)

        if df.empty:
            raise HTTPException(
                status_code=404,
                detail="Degradation dataset is empty."
            )

        missing_columns = set(FEATURE_COLUMNS) - set(df.columns)

        if missing_columns:
            raise HTTPException(
                status_code=400,
                detail=f"Missing feature columns: {sorted(missing_columns)}"
            )

        latest_row = df[FEATURE_COLUMNS].tail(1)

        prediction = int(model.predict(latest_row)[0])

        risk_probability = None

        if hasattr(model, "predict_proba"):
            risk_probability = float(
                model.predict_proba(latest_row)[0][1]
            )

        return {
            "status": "success",
            "prediction": prediction,
            "risk_probability": risk_probability,
            "risk_level": "High" if prediction == 1 else "Low",
            "data_note": (
                "Experimental prediction based on the latest available "
                "dataset row; not a live production forecast."
            )
        }

    except HTTPException:
        raise

    except Exception as exc:
        raise HTTPException(
            status_code=500,
            detail=f"Prediction failed: {exc}"
        )