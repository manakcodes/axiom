from fastapi import APIRouter, status
from datetime import datetime, timezone

HEALTH_ROUTER = APIRouter(prefix="/health", tags=["HEALTH"])


@HEALTH_ROUTER.get("/", status_code=status.HTTP_200_OK)
async def health():
    return {
        "status": "OK",
        "state": "HEALTHY",
        "timestamp": datetime.now(timezone.utc),
        "code": True,
        "author": "manak",
        "app": "axiom",
        "description": "Math Utility API",
    }
