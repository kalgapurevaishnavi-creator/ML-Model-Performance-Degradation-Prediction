
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.app.api.v1.router import router

app = FastAPI(
    title="ML Model Performance Degradation API",
    description="API for monitoring ML model performance and degradation.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5173",
        "http://localhost:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {
        "message": "ML Model Performance Degradation API is running"
    }

@app.get("/health")
def health():
    return {"status": "healthy"}

app.include_router(router, prefix="/api/v1")
