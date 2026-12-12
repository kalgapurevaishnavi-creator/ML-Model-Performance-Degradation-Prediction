from pathlib import Path

import pandas as pd
from fastapi import APIRouter, HTTPException

router = APIRouter()

ARTIFACTS_DIR = (
    Path(__file__).resolve().parents[3]
    / "ml"
    / "artifacts"
)

METRICS_FILE = ARTIFACTS_DIR / "window_performance.csv"


@router.get("/")
def get_performance_history():
    if not METRICS_FILE.exists():
        raise HTTPException(
            status_code=404,
            detail="Window performance file not found."
        )

    try:
        df = pd.read_csv(METRICS_FILE)

        if df.empty:
            return {
                "total_windows": 0,
                "performance": []
            }

        df = df.sort_values("window")

        return {
            "total_windows": len(df),
            "performance": df.where(
                pd.notna(df), None
            ).to_dict(orient="records")
        }

    except (OSError, ValueError) as exc:
        raise HTTPException(
            status_code=500,
            detail=f"Unable to read performance data: {exc}"
        )