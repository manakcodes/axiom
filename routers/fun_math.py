from time import time
from fastapi import APIRouter, Query, status
from ..schema.api_response import API_RESPONSE
from ..utility.fun_math_utility import (
    magic_square,
    fizzbuzz,
    fizzbuzz_custom,
    pi_digits,
    e_digits,
    is_happy,
    generate_happy,
    is_automorphic,
    is_kaprekar,
    kaprekar_routine,
    generate_narcissistic,
    goldbachs,
)

FUN_ROUTER = APIRouter(prefix="/fun", tags=["FUN"])


@FUN_ROUTER.get("/magic-square", status_code=status.HTTP_200_OK)
async def magic_square_route(n: int = Query(..., gt=0)):
    result = magic_square(n)
    if result is None:
        return API_RESPONSE(
            data=[None],
            status="FAILURE",
            code=400,
            error_message="INVALID INPUT — n MUST BE ODD AND GREATER THAN 2",
            message="MAGIC SQUARE ONLY WORKS FOR ODD n >= 3",
            execution_time=time(),
        )
    return API_RESPONSE(
        data=[result],
        status="SUCCESS",
        code=200,
        error_message=None,
        message=f"{n}×{n} MAGIC SQUARE GENERATED",
        execution_time=time(),
    )


@FUN_ROUTER.get("/fizzbuzz", status_code=status.HTTP_200_OK)
async def fizzbuzz_route(limit: int = Query(..., gt=0)):
    result = fizzbuzz(limit)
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
        message=f"FIZZBUZZ UP TO {limit}",
        execution_time=time(),
    )


@FUN_ROUTER.get("/fizzbuzz/custom", status_code=status.HTTP_200_OK)
async def fizzbuzz_custom_route(
    limit: int = Query(..., gt=0),
    divisors: str = Query(..., description="comma separated divisors e.g. 3,5,7"),
    words: str = Query(..., description="comma separated words e.g. Fizz,Buzz,Bazz"),
):
    try:
        div_list = [int(d.strip()) for d in divisors.split(",")]
        word_list = [w.strip() for w in words.split(",")]
    except ValueError:
        return API_RESPONSE(
            data=[None],
            status="FAILURE",
            code=400,
            error_message="INVALID DIVISORS — must be integers",
            message="divisors MUST BE COMMA SEPARATED INTEGERS e.g. 3,5,7",
            execution_time=time(),
        )

    if len(div_list) != len(word_list):
        return API_RESPONSE(
            data=[None],
            status="FAILURE",
            code=400,
            error_message="MISMATCH — number of divisors and words must be equal",
            message=f"GOT {len(div_list)} DIVISORS AND {len(word_list)} WORDS",
            execution_time=time(),
        )

    rules = [{"divisor": d, "word": w} for d, w in zip(div_list, word_list)]
    result = fizzbuzz_custom(limit, rules)

    if result is None:
        return API_RESPONSE(
            data=[None],
            status="FAILURE",
            code=400,
            error_message="INVALID INPUT",
            message="CHECK YOUR DIVISORS AND WORDS",
            execution_time=time(),
        )
    return API_RESPONSE(
        data=[result],
        status="SUCCESS",
        code=200,
        error_message=None,
        message=f"CUSTOM FIZZBUZZ UP TO {limit} WITH {len(rules)} RULES",
        execution_time=time(),
    )


@FUN_ROUTER.get("/pi/digits", status_code=status.HTTP_200_OK)
async def pi_digits_route(n: int = Query(default=100, gt=0, le=10000)):
    result = pi_digits(n)
    if result is None:
        return API_RESPONSE(
            data=[None],
            status="FAILURE",
            code=400,
            error_message="INVALID INPUT",
            message="n MUST BE BETWEEN 1 AND 10000",
            execution_time=time(),
        )
    return API_RESPONSE(
        data=[result],
        status="SUCCESS",
        code=200,
        error_message=None,
        message=f"FIRST {n} DIGITS OF PI",
        execution_time=time(),
    )


@FUN_ROUTER.get("/e/digits", status_code=status.HTTP_200_OK)
async def e_digits_route(n: int = Query(default=100, gt=0, le=10000)):
    result = e_digits(n)
    if result is None:
        return API_RESPONSE(
            data=[None],
            status="FAILURE",
            code=400,
            error_message="INVALID INPUT",
            message="n MUST BE BETWEEN 1 AND 10000",
            execution_time=time(),
        )
    return API_RESPONSE(
        data=[result],
        status="SUCCESS",
        code=200,
        error_message=None,
        message=f"FIRST {n} DIGITS OF EULER'S NUMBER",
        execution_time=time(),
    )


@FUN_ROUTER.get("/happy/check", status_code=status.HTTP_200_OK)
async def happy_check(n: int = Query(..., gt=0)):
    result = is_happy(n)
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
        message=f"HAPPY NUMBER CHECK FOR {n}",
        execution_time=time(),
    )


@FUN_ROUTER.get("/happy/generate", status_code=status.HTTP_200_OK)
async def happy_generate(limit: int = Query(..., gt=0)):
    result = generate_happy(limit)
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
        message=f"ALL HAPPY NUMBERS UP TO {limit}",
        execution_time=time(),
    )


@FUN_ROUTER.get("/automorphic/check", status_code=status.HTTP_200_OK)
async def automorphic_check(n: int = Query(..., ge=0)):
    result = is_automorphic(n)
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
        message=f"AUTOMORPHIC CHECK FOR {n}",
        execution_time=time(),
    )


@FUN_ROUTER.get("/kaprekar/check", status_code=status.HTTP_200_OK)
async def kaprekar_check(n: int = Query(..., gt=0)):
    result = is_kaprekar(n)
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
        message=f"KAPREKAR CHECK FOR {n}",
        execution_time=time(),
    )


@FUN_ROUTER.get("/kaprekar/routine", status_code=status.HTTP_200_OK)
async def kaprekar_routine_route(n: int = Query(..., gt=0, le=9999)):
    result = kaprekar_routine(n)
    if result is None:
        return API_RESPONSE(
            data=[None],
            status="FAILURE",
            code=400,
            error_message="INVALID INPUT — all same digits or out of range",
            message="n MUST BE A 4 DIGIT NUMBER WITH AT LEAST 2 DIFFERENT DIGITS",
            execution_time=time(),
        )
    return API_RESPONSE(
        data=[result],
        status="SUCCESS",
        code=200,
        error_message=None,
        message=f"KAPREKAR ROUTINE STARTING FROM {n}",
        execution_time=time(),
    )


@FUN_ROUTER.get("/narcissistic/generate", status_code=status.HTTP_200_OK)
async def narcissistic_generate(digits: int = Query(default=3, gt=0, le=7)):
    result = generate_narcissistic(digits)
    if result is None:
        return API_RESPONSE(
            data=[None],
            status="FAILURE",
            code=400,
            error_message="INVALID INPUT",
            message="digits MUST BE BETWEEN 1 AND 7",
            execution_time=time(),
        )
    return API_RESPONSE(
        data=[result],
        status="SUCCESS",
        code=200,
        error_message=None,
        message=f"ALL {digits} DIGIT NARCISSISTIC NUMBERS",
        execution_time=time(),
    )


@FUN_ROUTER.get("/goldbachs", status_code=status.HTTP_200_OK)
async def goldbachs_route(n: int = Query(..., gt=2)):
    result = goldbachs(n)
    if result is None:
        return API_RESPONSE(
            data=[None],
            status="FAILURE",
            code=400,
            error_message="INVALID INPUT — n MUST BE AN EVEN NUMBER GREATER THAN 2",
            message="GOLDBACH'S CONJECTURE ONLY APPLIES TO EVEN NUMBERS > 2",
            execution_time=time(),
        )
    return API_RESPONSE(
        data=[result],
        status="SUCCESS",
        code=200,
        error_message=None,
        message=f"GOLDBACH PAIRS FOR {n}",
        execution_time=time(),
    )
