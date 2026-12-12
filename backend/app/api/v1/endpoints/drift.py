import json
from pathlib import Path

from fastapi import APIRouter, HTTPException

router = APIRouter()

PROJECT_ROOT = Path(__file__).resolve().parents[5]
DRIFT_REPORT_FILE = PROJECT_ROOT / "reports" / "drift_report.json"


@router.get("/")
def get_drift_report():
    if not DRIFT_REPORT_FILE.exists():
        raise HTTPException(
            status_code=404,
            detail="Drift report file not found."
        )

    try:
        with open(DRIFT_REPORT_FILE, "r", encoding="utf-8") as file:
            report = json.load(file)

        return {
            "status": "success",
            "report": report
        }

    except (OSError, json.JSONDecodeError) as exc:
        raise HTTPException(
            status_code=500,
            detail=f"Unable to read drift report: {exc}"
        )