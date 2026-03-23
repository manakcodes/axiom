from time import time
from fastapi import APIRouter, Query, status
from ..schema.api_response import API_RESPONSE
from ..utility.sequences_utility import (
    arithmetic_sequence,
    geometric_sequence,
    square_numbers,
    cube_numbers,
    triangular_numbers,
    catalan_numbers,
    lucas_numbers,
    collatz_sequence,
    collatz_steps,
)

SEQUENCES_ROUTER = APIRouter(prefix="/sequences", tags=["SEQUENCES"])


@SEQUENCES_ROUTER.get("/arithmetic", status_code=status.HTTP_200_OK)
async def arithmetic(
    start: float = Query(...),
    diff: float = Query(...),
    terms: int = Query(..., gt=0),
):
    result = arithmetic_sequence(start, diff, terms)
    if result is None:
        return API_RESPONSE(
            data=[None],
            status="FAILURE",
            code=400,
            error_message="INVALID INPUT",
            message="terms MUST BE A POSITIVE INTEGER",
            execution_time=time(),
        )
    return API_RESPONSE(
        data=[result],
        status="SUCCESS",
        code=200,
        error_message=None,
        message=f"ARITHMETIC SEQUENCE — {terms} TERMS STARTING AT {start} WITH DIFFERENCE {diff}",
        execution_time=time(),
    )


@SEQUENCES_ROUTER.get("/geometric", status_code=status.HTTP_200_OK)
async def geometric(
    start: float = Query(...),
    ratio: float = Query(...),
    terms: int = Query(..., gt=0),
):
    result = geometric_sequence(start, ratio, terms)
    if result is None:
        return API_RESPONSE(
            data=[None],
            status="FAILURE",
            code=400,
            error_message="INVALID INPUT — ratio CANNOT BE 0",
            message="terms MUST BE POSITIVE AND ratio MUST NOT BE 0",
            execution_time=time(),
        )
    return API_RESPONSE(
        data=[result],
        status="SUCCESS",
        code=200,
        error_message=None,
        message=f"GEOMETRIC SEQUENCE — {terms} TERMS STARTING AT {start} WITH RATIO {ratio}",
        execution_time=time(),
    )


@SEQUENCES_ROUTER.get("/square", status_code=status.HTTP_200_OK)
async def square(n: int = Query(..., gt=0)):
    result = square_numbers(n)
    if result is None:
        return API_RESPONSE(
            data=[None],
            status="FAILURE",
            code=400,
            error_message="INVALID INPUT",
            message="n MUST BE A POSITIVE INTEGER",
            execution_time=time(),
        )
    return API_RESPONSE(
        data=[result],
        status="SUCCESS",
        code=200,
        error_message=None,
        message=f"FIRST {n} SQUARE NUMBERS",
        execution_time=time(),
    )


@SEQUENCES_ROUTER.get("/cube", status_code=status.HTTP_200_OK)
async def cube(n: int = Query(..., gt=0)):
    result = cube_numbers(n)
    if result is None:
        return API_RESPONSE(
            data=[None],
            status="FAILURE",
            code=400,
            error_message="INVALID INPUT",
            message="n MUST BE A POSITIVE INTEGER",
            execution_time=time(),
        )
    return API_RESPONSE(
        data=[result],
        status="SUCCESS",
        code=200,
        error_message=None,
        message=f"FIRST {n} CUBE NUMBERS",
        execution_time=time(),
    )


@SEQUENCES_ROUTER.get("/triangular", status_code=status.HTTP_200_OK)
async def triangular(n: int = Query(..., gt=0)):
    result = triangular_numbers(n)
    if result is None:
        return API_RESPONSE(
            data=[None],
            status="FAILURE",
            code=400,
            error_message="INVALID INPUT",
            message="n MUST BE A POSITIVE INTEGER",
            execution_time=time(),
        )
    return API_RESPONSE(
        data=[result],
        status="SUCCESS",
        code=200,
        error_message=None,
        message=f"FIRST {n} TRIANGULAR NUMBERS",
        execution_time=time(),
    )


@SEQUENCES_ROUTER.get("/catalan", status_code=status.HTTP_200_OK)
async def catalan(n: int = Query(..., gt=0)):
    result = catalan_numbers(n)
    if result is None:
        return API_RESPONSE(
            data=[None],
            status="FAILURE",
            code=400,
            error_message="INVALID INPUT",
            message="n MUST BE A POSITIVE INTEGER",
            execution_time=time(),
        )
    return API_RESPONSE(
        data=[result],
        status="SUCCESS",
        code=200,
        error_message=None,
        message=f"FIRST {n} CATALAN NUMBERS",
        execution_time=time(),
    )


@SEQUENCES_ROUTER.get("/lucas", status_code=status.HTTP_200_OK)
async def lucas(n: int = Query(..., gt=0)):
    result = lucas_numbers(n)
    if result is None:
        return API_RESPONSE(
            data=[None],
            status="FAILURE",
            code=400,
            error_message="INVALID INPUT",
            message="n MUST BE A POSITIVE INTEGER",
            execution_time=time(),
        )
    return API_RESPONSE(
        data=[result],
        status="SUCCESS",
        code=200,
        error_message=None,
        message=f"FIRST {n} LUCAS NUMBERS",
        execution_time=time(),
    )


@SEQUENCES_ROUTER.get("/collatz", status_code=status.HTTP_200_OK)
async def collatz(n: int = Query(..., gt=0)):
    result = collatz_sequence(n)
    if result is None:
        return API_RESPONSE(
            data=[None],
            status="FAILURE",
            code=400,
            error_message="INVALID INPUT",
            message="n MUST BE A POSITIVE INTEGER",
            execution_time=time(),
        )
    return API_RESPONSE(
        data=[result],
        status="SUCCESS",
        code=200,
        error_message=None,
        message=f"COLLATZ SEQUENCE STARTING FROM {n}",
        execution_time=time(),
    )


@SEQUENCES_ROUTER.get("/collatz/steps", status_code=status.HTTP_200_OK)
async def collatz_steps_route(n: int = Query(..., gt=0)):
    result = collatz_steps(n)
    if result is None:
        return API_RESPONSE(
            data=[None],
            status="FAILURE",
            code=400,
            error_message="INVALID INPUT",
            message="n MUST BE A POSITIVE INTEGER",
            execution_time=time(),
        )
    return API_RESPONSE(
        data=[result],
        status="SUCCESS",
        code=200,
        error_message=None,
        message=f"COLLATZ STEPS FROM {n} TO 1",
        execution_time=time(),
    )
