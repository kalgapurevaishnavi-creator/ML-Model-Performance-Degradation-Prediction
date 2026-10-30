from fastapi import FastAPI
from backend.app.api.v1.router import router

app = FastAPI(
    title="ML Model Performance Degradation API",
    description="API for monitoring ML model performance and degradation.",
    version="1.0.0",
)

@app.get("/")
def root():
    return {"message": "ML Model Performance Degradation API is running"}

@app.get("/health")
def health():
    return {"status": "healthy"}

app.include_router(router, prefix="/api/v1")
