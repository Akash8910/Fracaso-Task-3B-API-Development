
from fastapi import FastAPI
from app.routers.clock import router as clock_router

app = FastAPI(
    title="Digital Clock API",
    description="REST API for current date, time, timezone, and time formats.",
    version="1.0.0",
)

app.include_router(clock_router)


@app.get("/")
def root():
    return {
        "success": True,
        "message": "Welcome to Digital Clock API",
        "docs": "/docs",
    }


@app.get("/health")
def health_check():
    return {
        "success": True,
        "status": "healthy",
        "service": "Digital Clock API",
    }
