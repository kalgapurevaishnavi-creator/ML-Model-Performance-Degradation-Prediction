from fastapi import APIRouter
from backend.app.api.v1.endpoints.degradation import router as degradation_router

router = APIRouter()

@router.get("/status")
def get_status():
    return {"status": "API is running"}

router.include_router(degradation_router, prefix="/degradation", tags=["Degradation"])
