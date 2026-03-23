from time import time
from fastapi import APIRouter, Query, status
from ..schema.api_response import API_RESPONSE
from ..utility.convert_utility import (
    decimal_to_binary,
    decimal_to_hex,
    decimal_to_octal,
    binary_to_decimal,
    hex_to_decimal,
    octal_to_decimal,
    decimal_to_roman,
    roman_to_decimal,
    degrees_to_radians,
    radians_to_degrees,
)

CONVERT_ROUTER = APIRouter(prefix="/convert", tags=["CONVERT"])


@CONVERT_ROUTER.get("/decimal/to-binary", status_code=status.HTTP_200_OK)
async def dec_to_bin(n: int = Query(..., ge=0)):
    result = decimal_to_binary(n)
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
        message=f"DECIMAL {n} TO BINARY",
        execution_time=time(),
    )


@CONVERT_ROUTER.get("/decimal/to-hex", status_code=status.HTTP_200_OK)
async def dec_to_hex(n: int = Query(..., ge=0)):
    result = decimal_to_hex(n)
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
        message=f"DECIMAL {n} TO HEX",
        execution_time=time(),
    )


@CONVERT_ROUTER.get("/decimal/to-octal", status_code=status.HTTP_200_OK)
async def dec_to_oct(n: int = Query(..., ge=0)):
    result = decimal_to_octal(n)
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
        message=f"DECIMAL {n} TO OCTAL",
        execution_time=time(),
    )


@CONVERT_ROUTER.get("/binary/to-decimal", status_code=status.HTTP_200_OK)
async def bin_to_dec(n: str = Query(..., description="Binary string e.g. 11111111")):
    result = binary_to_decimal(n)
    if result is None:
        return API_RESPONSE(
            data=[None],
            status="FAILURE",
            code=400,
            error_message="INVALID INPUT — only 0 and 1 allowed",
            message="n MUST BE A VALID BINARY STRING e.g. 11111111",
            execution_time=time(),
        )
    return API_RESPONSE(
        data=[result],
        status="SUCCESS",
        code=200,
        error_message=None,
        message=f"BINARY {n} TO DECIMAL",
        execution_time=time(),
    )


@CONVERT_ROUTER.get("/hex/to-decimal", status_code=status.HTTP_200_OK)
async def hex_to_dec(n: str = Query(..., description="Hex string e.g. FF or 0xFF")):
    result = hex_to_decimal(n)
    if result is None:
        return API_RESPONSE(
            data=[None],
            status="FAILURE",
            code=400,
            error_message="INVALID INPUT — invalid hex characters",
            message="n MUST BE A VALID HEX STRING e.g. FF or 0xFF",
            execution_time=time(),
        )
    return API_RESPONSE(
        data=[result],
        status="SUCCESS",
        code=200,
        error_message=None,
        message=f"HEX {n} TO DECIMAL",
        execution_time=time(),
    )


@CONVERT_ROUTER.get("/octal/to-decimal", status_code=status.HTTP_200_OK)
async def oct_to_dec(n: str = Query(..., description="Octal string e.g. 377")):
    result = octal_to_decimal(n)
    if result is None:
        return API_RESPONSE(
            data=[None],
            status="FAILURE",
            code=400,
            error_message="INVALID INPUT — only digits 0-7 allowed",
            message="n MUST BE A VALID OCTAL STRING e.g. 377",
            execution_time=time(),
        )
    return API_RESPONSE(
        data=[result],
        status="SUCCESS",
        code=200,
        error_message=None,
        message=f"OCTAL {n} TO DECIMAL",
        execution_time=time(),
    )


@CONVERT_ROUTER.get("/roman", status_code=status.HTTP_200_OK)
async def to_roman(n: int = Query(..., gt=0, le=3999)):
    result = decimal_to_roman(n)
    if result is None:
        return API_RESPONSE(
            data=[None],
            status="FAILURE",
            code=400,
            error_message="INVALID INPUT — out of range",
            message="n MUST BE BETWEEN 1 AND 3999",
            execution_time=time(),
        )
    return API_RESPONSE(
        data=[result],
        status="SUCCESS",
        code=200,
        error_message=None,
        message=f"DECIMAL {n} TO ROMAN NUMERALS",
        execution_time=time(),
    )


@CONVERT_ROUTER.get("/roman/decode", status_code=status.HTTP_200_OK)
async def from_roman(
    r: str = Query(..., description="Roman numeral string e.g. MMXXVI")
):
    result = roman_to_decimal(r)
    if result is None:
        return API_RESPONSE(
            data=[None],
            status="FAILURE",
            code=400,
            error_message="INVALID ROMAN NUMERAL",
            message="r MUST BE A VALID ROMAN NUMERAL e.g. MMXXVI",
            execution_time=time(),
        )
    return API_RESPONSE(
        data=[result],
        status="SUCCESS",
        code=200,
        error_message=None,
        message=f"ROMAN {r.upper()} TO DECIMAL",
        execution_time=time(),
    )


@CONVERT_ROUTER.get("/degrees/to-radians", status_code=status.HTTP_200_OK)
async def deg_to_rad(d: float = Query(..., description="Angle in degrees")):
    result = degrees_to_radians(d)
    if result is None:
        return API_RESPONSE(
            data=[None],
            status="FAILURE",
            code=400,
            error_message="INVALID INPUT",
            message="d MUST BE A VALID NUMBER",
            execution_time=time(),
        )
    return API_RESPONSE(
        data=[result],
        status="SUCCESS",
        code=200,
        error_message=None,
        message=f"{d} DEGREES TO RADIANS",
        execution_time=time(),
    )


@CONVERT_ROUTER.get("/radians/to-degrees", status_code=status.HTTP_200_OK)
async def rad_to_deg(r: float = Query(..., description="Angle in radians")):
    result = radians_to_degrees(r)
    if result is None:
        return API_RESPONSE(
            data=[None],
            status="FAILURE",
            code=400,
            error_message="INVALID INPUT",
            message="r MUST BE A VALID NUMBER",
            execution_time=time(),
        )
    return API_RESPONSE(
        data=[result],
        status="SUCCESS",
        code=200,
        error_message=None,
        message=f"{r} RADIANS TO DEGREES",
        execution_time=time(),
    )
