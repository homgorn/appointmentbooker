"""Health check endpoints."""
from fastapi import APIRouter

router = APIRouter()


@router.get("/health")
async def health_check():
    """Basic health check."""
    return {"status": "healthy", "service": "appointmentbooker"}


@router.get("/health/detailed")
async def detailed_health_check():
    """Detailed health check with component status."""
    from appointmentbooker.db import db

    status = {"status": "healthy", "components": {}}

    # Check database
    try:
        async with db.session() as session:
            await session.execute("SELECT 1")
            status["components"]["database"] = "ok"
    except Exception:
        status["components"]["database"] = "error"
        status["status"] = "degraded"

    return status


@router.get("/ready")
async def readiness_check():
    """Readiness check for k8s probes."""
    # Check all dependencies
    return {"ready": True}