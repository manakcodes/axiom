from time import time
from fastapi import APIRouter, Query, status
from ..schema.api_response import API_RESPONSE
from ..utility.numbers_utility import (
    is_prime,
    generate_primes,
    nth_prime,
    next_prime,
    prime_factors,
    fibonacci_nth,
    fibonacci_series,
    is_fibonacci,
    factorial,
    gcd,
    lcm,
    is_armstrong,
    generate_armstrong,
    is_perfect,
    generate_perfect,
    is_palindrome_number,
    is_abundant,
    is_harshad,
)

NUMBERS_ROUTER = APIRouter(prefix="/numbers", tags=["NUMBERS"])


@NUMBERS_ROUTER.get("/prime/check", status_code=status.HTTP_200_OK)
async def prime_check(n: int = Query(..., gt=0)):
    result = is_prime(n)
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
        message=f"PRIME CHECK FOR {n}",
        execution_time=time(),
    )


@NUMBERS_ROUTER.get("/prime/generate", status_code=status.HTTP_200_OK)
async def prime_generate(limit: int = Query(..., gt=1)):
    result = generate_primes(limit)
    if result is None:
        return API_RESPONSE(
            data=[None],
            status="FAILURE",
            code=400,
            error_message="INVALID INPUT",
            message="limit MUST BE GREATER THAN 1",
            execution_time=time(),
        )
    return API_RESPONSE(
        data=[result],
        status="SUCCESS",
        code=200,
        error_message=None,
        message=f"ALL PRIMES UP TO {limit}",
        execution_time=time(),
    )


@NUMBERS_ROUTER.get("/prime/nth", status_code=status.HTTP_200_OK)
async def prime_nth(n: int = Query(..., gt=0)):
    result = nth_prime(n)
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
        message=f"{n}TH PRIME NUMBER",
        execution_time=time(),
    )


@NUMBERS_ROUTER.get("/prime/next", status_code=status.HTTP_200_OK)
async def prime_next(n: int = Query(..., gt=0)):
    result = next_prime(n)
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
        message=f"NEXT PRIME AFTER {n}",
        execution_time=time(),
    )


@NUMBERS_ROUTER.get("/prime/factors", status_code=status.HTTP_200_OK)
async def prime_factorization(n: int = Query(..., gt=1)):
    result = prime_factors(n)
    if result is None:
        return API_RESPONSE(
            data=[None],
            status="FAILURE",
            code=400,
            error_message="INVALID INPUT",
            message="n MUST BE GREATER THAN 1",
            execution_time=time(),
        )
    return API_RESPONSE(
        data=[result],
        status="SUCCESS",
        code=200,
        error_message=None,
        message=f"PRIME FACTORIZATION OF {n}",
        execution_time=time(),
    )


@NUMBERS_ROUTER.get("/fibonacci/nth", status_code=status.HTTP_200_OK)
async def fib_nth(n: int = Query(..., gt=0)):
    result = fibonacci_nth(n)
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
        message=f"{n}TH FIBONACCI NUMBER",
        execution_time=time(),
    )


@NUMBERS_ROUTER.get("/fibonacci/series", status_code=status.HTTP_200_OK)
async def fib_series(n: int = Query(..., gt=0)):
    result = fibonacci_series(n)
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
        message=f"FIRST {n} FIBONACCI NUMBERS",
        execution_time=time(),
    )


@NUMBERS_ROUTER.get("/fibonacci/check", status_code=status.HTTP_200_OK)
async def fib_check(n: int = Query(..., ge=0)):
    result = is_fibonacci(n)
    if result is None:
        return API_RESPONSE(
            data=[None],
            status="FAILURE",
            code=400,
            error_message="INVALID INPUT",
            message="n MUST BE A NON NEGATIVE INTEGER",
            execution_time=time(),
        )
    return API_RESPONSE(
        data=[result],
        status="SUCCESS",
        code=200,
        error_message=None,
        message=f"FIBONACCI CHECK FOR {n}",
        execution_time=time(),
    )


@NUMBERS_ROUTER.get("/factorial", status_code=status.HTTP_200_OK)
async def factorial_route(n: int = Query(..., ge=0)):
    result = factorial(n)
    if result is None:
        return API_RESPONSE(
            data=[None],
            status="FAILURE",
            code=400,
            error_message="INVALID INPUT",
            message="n MUST BE A NON NEGATIVE INTEGER",
            execution_time=time(),
        )
    return API_RESPONSE(
        data=[result],
        status="SUCCESS",
        code=200,
        error_message=None,
        message=f"FACTORIAL OF {n}",
        execution_time=time(),
    )


@NUMBERS_ROUTER.get("/gcd", status_code=status.HTTP_200_OK)
async def gcd_route(a: int = Query(..., gt=0), b: int = Query(..., gt=0)):
    result = gcd(a, b)
    if result is None:
        return API_RESPONSE(
            data=[None],
            status="FAILURE",
            code=400,
            error_message="INVALID INPUT",
            message="a AND b MUST BE POSITIVE INTEGERS",
            execution_time=time(),
        )
    return API_RESPONSE(
        data=[result],
        status="SUCCESS",
        code=200,
        error_message=None,
        message=f"GCD OF {a} AND {b}",
        execution_time=time(),
    )


@NUMBERS_ROUTER.get("/lcm", status_code=status.HTTP_200_OK)
async def lcm_route(a: int = Query(..., gt=0), b: int = Query(..., gt=0)):
    result = lcm(a, b)
    if result is None:
        return API_RESPONSE(
            data=[None],
            status="FAILURE",
            code=400,
            error_message="INVALID INPUT",
            message="a AND b MUST BE POSITIVE INTEGERS",
            execution_time=time(),
        )
    return API_RESPONSE(
        data=[result],
        status="SUCCESS",
        code=200,
        error_message=None,
        message=f"LCM OF {a} AND {b}",
        execution_time=time(),
    )


@NUMBERS_ROUTER.get("/armstrong/check", status_code=status.HTTP_200_OK)
async def armstrong_check(n: int = Query(..., ge=0)):
    result = is_armstrong(n)
    if result is None:
        return API_RESPONSE(
            data=[None],
            status="FAILURE",
            code=400,
            error_message="INVALID INPUT",
            message="n MUST BE A NON NEGATIVE INTEGER",
            execution_time=time(),
        )
    return API_RESPONSE(
        data=[result],
        status="SUCCESS",
        code=200,
        error_message=None,
        message=f"ARMSTRONG CHECK FOR {n}",
        execution_time=time(),
    )


@NUMBERS_ROUTER.get("/armstrong/generate", status_code=status.HTTP_200_OK)
async def armstrong_generate(limit: int = Query(..., gt=0)):
    result = generate_armstrong(limit)
    if result is None:
        return API_RESPONSE(
            data=[None],
            status="FAILURE",
            code=400,
            error_message="INVALID INPUT",
            message="limit MUST BE A POSITIVE INTEGER",
            execution_time=time(),
        )
    return API_RESPONSE(
        data=[result],
        status="SUCCESS",
        code=200,
        error_message=None,
        message=f"ALL ARMSTRONG NUMBERS UP TO {limit}",
        execution_time=time(),
    )


@NUMBERS_ROUTER.get("/perfect/check", status_code=status.HTTP_200_OK)
async def perfect_check(n: int = Query(..., gt=0)):
    result = is_perfect(n)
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
        message=f"PERFECT NUMBER CHECK FOR {n}",
        execution_time=time(),
    )


@NUMBERS_ROUTER.get("/perfect/generate", status_code=status.HTTP_200_OK)
async def perfect_generate(limit: int = Query(..., gt=0)):
    result = generate_perfect(limit)
    if result is None:
        return API_RESPONSE(
            data=[None],
            status="FAILURE",
            code=400,
            error_message="INVALID INPUT",
            message="limit MUST BE A POSITIVE INTEGER",
            execution_time=time(),
        )
    return API_RESPONSE(
        data=[result],
        status="SUCCESS",
        code=200,
        error_message=None,
        message=f"ALL PERFECT NUMBERS UP TO {limit}",
        execution_time=time(),
    )


@NUMBERS_ROUTER.get("/palindrome/check", status_code=status.HTTP_200_OK)
async def palindrome_check(n: int = Query(..., ge=0)):
    result = is_palindrome_number(n)
    if result is None:
        return API_RESPONSE(
            data=[None],
            status="FAILURE",
            code=400,
            error_message="INVALID INPUT",
            message="n MUST BE A NON NEGATIVE INTEGER",
            execution_time=time(),
        )
    return API_RESPONSE(
        data=[result],
        status="SUCCESS",
        code=200,
        error_message=None,
        message=f"PALINDROME CHECK FOR {n}",
        execution_time=time(),
    )


@NUMBERS_ROUTER.get("/abundant/check", status_code=status.HTTP_200_OK)
async def abundant_check(n: int = Query(..., gt=0)):
    result = is_abundant(n)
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
        message=f"ABUNDANT NUMBER CHECK FOR {n}",
        execution_time=time(),
    )


@NUMBERS_ROUTER.get("/harshad/check", status_code=status.HTTP_200_OK)
async def harshad_check(n: int = Query(..., gt=0)):
    result = is_harshad(n)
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
        message=f"HARSHAD NUMBER CHECK FOR {n}",
        execution_time=time(),
    )
