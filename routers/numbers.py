from fastapi import APIRouter, Path, Query, status
from axiom.schema.api_response import API_RESPONSE
import axiom.utility.numbers_utility as numutils
from time import time


NUMBERS_ROUTER = APIRouter(prefix="/numbers", tags=["NUMBERS"])


@NUMBERS_ROUTER.get("/check-prime/{num}/", status_code=status.HTTP_200_OK)
async def check_prime(
    num: int = Path(
        ...,
        gt=0,
        description="the value of this field should be of type **INT** and should be **GREATER than 0**",
    )
):
    if num == 1:
        return API_RESPONSE(
            status="SUCCESS",
            code=200,
            message="1 IS NEITHER A PRIME NUMBER NOR A COMPOSITE NUMBER",
            error_message="1 IS NEITHER A PRIME NUMBER NOR A COMPOSITE NUMBER",
            data=[None],
            route=f"/numbers/check-prime/{num}",
        )

    data = numutils.is_prime(num)

    if data is not None:
        return API_RESPONSE(
            status="SUCCESS",
            code=200,
            message=(
                f"{num} is a PRIME number" if data else f"{num} is a COMPOSITE number"
            ),
            error_message=None,
            data=[data],
            route=f"/numbers/check-prime/{num}",
            execution_time=time(),
        )


@NUMBERS_ROUTER.get("/generate-primes/", status_code=status.HTTP_200_OK)
async def generate_prime(
    start_range: int = Query(
        ...,
        gt=0,
        description="the value of this field should be of type **INT** and should be **GREATER than 0**",
    ),
    stop_range: int = Query(
        ...,
        gt=0,
        description="the value of this field should be of type **INT** and should be **GREATER than 0 and start_range**",
    ),
):
    if start_range < stop_range:

        normalized_start_range: int = (
            start_range + 1 if start_range == 1 else start_range
        )

        generated_primes = [
            num
            for num in range(normalized_start_range, stop_range + 1)
            if numutils.is_prime(num)
        ]

        return API_RESPONSE(
            status="SUCCESS",
            code=200,
            message=f"SUCCESSFULLY GENERATED PRIME NUMBERS BETWEEn {start_range} AND {stop_range} BOTH THE  NUMBERS INCLUDED (IF THEY ARE PRIME)",
            error_message=(
                None
                if start_range > 1
                else "DID NOT INCLUDED 1 IN THE GENERATED LIST OF PRIMES AS 1 IS NEITHER A PRIME NUMBER NOR A COMPOSITE NUMBER"
            ),
            data=generated_primes,
            route=f"numbers/generate-primes/?start_range={start_range}&stop_range={stop_range}",
            execution_time=time(),
        )

    return API_RESPONSE(
        status="FAILURE",
        code=200,
        message=f"ERROR !! CANNOT GENERATE PRIME NUMBERS",
        error_message=f"user passed -> (start_range: {start_range}), stop_range: {stop_range}, start_range should be lesser than stop_range an both the values should be greater than 0",
        data=[None],
        route=f"numbers/generate-primes/?start_range={start_range}&stop_range={stop_range}",
        execution_time=time(),
    )
