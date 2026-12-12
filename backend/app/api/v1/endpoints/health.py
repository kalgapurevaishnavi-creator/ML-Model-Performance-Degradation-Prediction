from pathlib import Path

from fastapi import APIRouter

router = APIRouter()

ARTIFACTS_DIR = (
    Path(__file__).resolve().parents[3]
    / "ml"
    / "artifacts"
)


@router.get("/")
def model_health():
    required_files = {
        "baseline_model": "baseline_model.joblib",
        "baseline_metrics": "baseline_metrics.json",
        "window_performance": "window_performance.csv",
        "degradation_model": "degradation_model.joblib",
    }

    files_status = {
        name: (ARTIFACTS_DIR / filename).exists()
        for name, filename in required_files.items()
    }

    available = sum(files_status.values())
    total = len(required_files)

    return {
        "status": "healthy" if available == total else "warning",
        "available_artifacts": available,
        "total_artifacts": total,
        "artifacts": files_status,
        "message": "Model artifact health check completed."
    }