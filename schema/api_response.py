import time
from datetime import datetime, timezone
from typing import Any, Dict, List


def API_RESPONSE(
    *,
    status: str = "SUCCESS",
    code: int = 200,
    message: str | None = None,
    error_message: str | None = None,
    data: List[Any | None] = [None],
    route: str = "/",
    execution_time: time = time.time(),
    timestamp: datetime = datetime.now(timezone.utc)
) -> Dict[str, Any]:

    return {
        "status": status,
        "code": code,
        "message": message,
        "error_message": error_message,
        "data": data,
        "meta": {
            "route": route,
            "execution_time": round(time.time() - execution_time, 4),
            "timestamp": timestamp,
        },
    }
