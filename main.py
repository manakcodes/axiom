import uvicorn
from fastapi import FastAPI, status
from fastapi.responses import JSONResponse
from datetime import datetime, timezone

from .routers import (
    convert,
    fun_math,
    geometry,
    health,
    numbers,
    sequences,
    statistics,
    test,
)

app = FastAPI(title="axiom", description="Math Utility API", version="1.0.0")


@app.get("/", status_code=status.HTTP_200_OK)
async def index():
    return JSONResponse(
        status_code=200,
        content={
            "app": "axiom",
            "tagline": "Mathematical Utility API",
            "version": "1.0.0",
            "author": "manak",
            "status": "RUNNING",
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "routers": [
                {
                    "prefix": "/numbers",
                    "description": "Number theory — primes, fibonacci, armstrong, perfect, GCD, LCM and more",
                    "endpoints": 18,
                },
                {
                    "prefix": "/sequences",
                    "description": "Mathematical sequences — arithmetic, geometric, collatz, lucas, catalan and more",
                    "endpoints": 9,
                },
                {
                    "prefix": "/statistics",
                    "description": "Statistical operations — mean, median, mode, variance, standard deviation",
                    "endpoints": 1,
                },
                {
                    "prefix": "/geometry",
                    "description": "Geometric calculations — area, perimeter, volume for all shapes",
                    "endpoints": 13,
                },
                {
                    "prefix": "/probability",
                    "description": "Probability tools — dice, cards, coins, lottery, combinations, permutations",
                    "endpoints": 11,
                },
                {
                    "prefix": "/convert",
                    "description": "Number system conversions — binary, hex, octal, roman, degrees, radians",
                    "endpoints": 10,
                },
                {
                    "prefix": "/fun",
                    "description": "Fun math — fizzbuzz, magic square, pi digits, happy numbers, kaprekar and more",
                    "endpoints": 12,
                },
            ],
            "docs": "/docs",
            "redoc": "/redoc",
            "health": "/health/status",
            "test": "/health/test",
        },
    )


all_routers = [
    health.HEALTH_ROUTER,
    test.TEST_ROUTER,
    numbers.NUMBERS_ROUTER,
    geometry.GEOMETRY_ROUTER,
    statistics.STATISTICS_ROUTER,
    sequences.SEQUENCES_ROUTER,
    fun_math.FUN_ROUTER,
    convert.CONVERT_ROUTER,
]


def main():
    print("Hello from axiom!")


for router in all_routers:
    app.include_router(router=router)


if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
    main()
