import json
from pathlib import Path

from fastapi import APIRouter, HTTPException

router = APIRouter()

ARTIFACTS_DIR = (
    Path(__file__).resolve().parents[3]
    / "ml"
    / "artifacts"
)


def read_metrics(filename: str):
    file_path = ARTIFACTS_DIR / filename

    if not file_path.exists():
        return None

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            return json.load(file)
    except (OSError, json.JSONDecodeError) as exc:
        raise HTTPException(
            status_code=500,
            detail=f"Unable to read {filename}: {exc}"
        )


@router.get("/")
def get_model_metrics():
    baseline = read_metrics("baseline_metrics.json")
    degradation = read_metrics("degradation_model_metrics.json")

    if baseline is None and degradation is None:
        raise HTTPException(
            status_code=404,
            detail="Model metrics files not found."
        )

    return {
        "status": "success",
        "baseline_metrics": baseline,
        "degradation_metrics": degradation
    }