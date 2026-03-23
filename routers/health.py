from fastapi import APIRouter, status
from fastapi.responses import JSONResponse
from datetime import datetime, timezone
import sys
import platform

HEALTH_ROUTER = APIRouter(prefix="/health", tags=["HEALTH"])


@HEALTH_ROUTER.get("/status", status_code=status.HTTP_200_OK)
async def health_status():
    return JSONResponse(
        status_code=200,
        content={
            "status": "OK",
            "state": "HEALTHY",
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "system": {
                "python": sys.version.split(" ")[0],
                "platform": platform.system(),
                "machine": platform.machine(),
                "os": platform.platform(),
            },
            "app": {
                "name": "axiom",
                "version": "1.0.0",
                "author": "manak",
                "description": "Mathematical Utility API",
                "github": "https://github.com/manakcodes/axiom",
            },
            "uptime_note": "Server is running and all routers are registered",
        },
    )


@HEALTH_ROUTER.get("/ping", status_code=status.HTTP_200_OK)
async def ping():
    return JSONResponse(
        status_code=200,
        content={
            "ping": "pong",
            "timestamp": datetime.now(timezone.utc).isoformat(),
        },
    )
