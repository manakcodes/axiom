from fastapi import APIRouter, status
from fastapi.responses import JSONResponse
from datetime import datetime, timezone

TEST_ROUTER = APIRouter(prefix="/test", tags=["TEST"])


@TEST_ROUTER.get("/", status_code=status.HTTP_200_OK)
async def test():
    return JSONResponse(
        status_code=200,
        content={
            "message": "These are the two possible response structures from Axiom",
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "success_response": {
                "description": "Returned when the request is valid and calculation succeeds",
                "structure": {
                    "data": ["<the actual result — always a list>"],
                    "status": "SUCCESS",
                    "code": 200,
                    "error_message": None,
                    "message": "<human readable description of what was calculated>",
                    "execution_time": "<unix timestamp of when response was generated>",
                },
                "example": {
                    "data": [{"number": 17, "is_prime": True}],
                    "status": "SUCCESS",
                    "code": 200,
                    "error_message": None,
                    "message": "PRIME CHECK FOR 17",
                    "execution_time": 1709123456.789,
                },
            },
            "failure_response": {
                "description": "Returned when the input is invalid or out of supported range",
                "structure": {
                    "data": [None],
                    "status": "FAILURE",
                    "code": 400,
                    "error_message": "<what went wrong>",
                    "message": "<what the valid input should look like>",
                    "execution_time": "<unix timestamp of when response was generated>",
                },
                "example": {
                    "data": [None],
                    "status": "FAILURE",
                    "code": 400,
                    "error_message": "INVALID INPUT",
                    "message": "n MUST BE A POSITIVE INTEGER",
                    "execution_time": 1709123456.789,
                },
            },
            "notes": [
                "data is always a list — even for single results",
                "code mirrors the HTTP status code",
                "execution_time is a unix timestamp from time()",
                "error_message is always None on success",
                "data is always [None] on failure",
            ],
        },
    )
