from fastapi import APIRouter

from backend.app.api.v1.endpoints.degradation import router as degradation_router
from backend.app.api.v1.endpoints.drift import router as drift_router
from backend.app.api.v1.endpoints.health import router as health_router
from backend.app.api.v1.endpoints.monitoring import router as monitoring_router
from backend.app.api.v1.endpoints.models import router as models_router
from backend.app.api.v1.endpoints.predictions import router as predictions_router

router = APIRouter()


@router.get("/status")
def get_status():
    return {"status": "API is running"}


router.include_router(health_router, prefix="/health", tags=["Model Health"])
router.include_router(monitoring_router, prefix="/monitoring", tags=["Performance Monitoring"])
router.include_router(drift_router, prefix="/drift", tags=["Data Drift"])
router.include_router(degradation_router, prefix="/degradation", tags=["Degradation"])

router.include_router(
    models_router,
    prefix="/models",
    tags=["Model Evaluation"]
)

router.include_router(
    predictions_router,
    prefix="/predictions",
    tags=["Predictions"]
)