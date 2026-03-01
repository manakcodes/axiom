from fastapi import FastAPI
from axiom.routers import (
    health,
    numbers,
    convert,
    fun_math,
    geometry,
    probability,
    statistics,
    sequences,
)
import uvicorn

"""
Number Theory   → 18 endpoints
Sequences       → 9  endpoints
Statistics      → 10 endpoints
Geometry        → 13 endpoints
Probability     → 11 endpoints
Conversion      → 10 endpoints
Fun Math        → 12 endpoints
────────────────────────────────
Total           → 83 endpoints

Day 1  → Number Theory + Sequences
Day 2  → Statistics + Geometry
Day 3  → Probability + Conversion
Day 4  → Fun Math + step by step feature
Day 5  → README + deploy
"""

app = FastAPI(title="axiom", description="Math utility API", version="1.0.0")

all_routers = [health.HEALTH_ROUTER, numbers.NUMBERS_ROUTER]


def main():
    print("Hello from axiom!")


for router in all_routers:
    app.include_router(router=router)


if __name__ == "__main__":
    main()
