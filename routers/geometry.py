from time import time
from fastapi import APIRouter, Path, Query, status
from ..schema.api_response import API_RESPONSE
from ..utility.geometry_utility import (
    circle,
    cone,
    cube,
    cylinder,
    rectangle,
    sphere,
    square,
    triangle,
)

GEOMETRY_ROUTER = APIRouter(prefix="/geometry", tags=["GEOMETRY"])


@GEOMETRY_ROUTER.get("/circle/{parameter}", status_code=status.HTTP_200_OK)
async def circle_parameter(
    parameter: str = Path(...), radius: float = Query(..., gt=0)
):
    result = circle(parameter=parameter, radius=radius)
    status: str = "SUCCESS" if result is not None else "FAILURE"
    code: int = 200 if result is not None else 400
    message: str = None
    error_message = None
    route = "/geometry/circle/"
    return API_RESPONSE(
        data=[result],
        status=status,
        code=code,
        message=message,
        error_message=error_message,
        route=route,
        timestamp=time(),
    )


@GEOMETRY_ROUTER.get("/rectangle/{parameter}", status_code=status.HTTP_200_OK)
async def circle_parameter(
    parameter: str = Path(...),
    length: float = Query(..., gt=0),
    breadth: float = Query(..., gt=0),
):
    result = rectangle(parameter=parameter, length=length, breadth=breadth)
    status: str = "SUCCESS" if result is not None else "FAILURE"
    code: int = 200 if result is not None else 400
    message: str = None
    error_message = None
    route = "/geometry/rectangle/"
    return API_RESPONSE(
        data=[result],
        status=status,
        code=code,
        message=message,
        error_message=error_message,
        route=route,
        timestamp=time(),
    )


@GEOMETRY_ROUTER.get("/triangle/{parameter}", status_code=status.HTTP_200_OK)
async def circle_parameter(
    parameter: str = Path(...),
    a: float = Query(..., gt=0),
    b: float = Query(..., gt=0),
    c: float = Query(..., gt=0),
):
    result = triangle(a, b, c, parameter)
    status: str = "SUCCESS" if result is not None else "FAILURE"
    code: int = 200 if result is not None else 400
    message: str = None
    error_message = None
    route = "/geometry/triangle/"
    return API_RESPONSE(
        data=[result],
        status=status,
        code=code,
        message=message,
        error_message=error_message,
        route=route,
        timestamp=time(),
    )


@GEOMETRY_ROUTER.get("/square/{parameter}", status_code=status.HTTP_200_OK)
async def circle_parameter(
    parameter: str = Path(...),
    side: float = Query(..., gt=0),
):
    result = square(side=side, parameter=parameter)
    status: str = "SUCCESS" if result is not None else "FAILURE"
    code: int = 200 if result is not None else 400
    message: str = None
    error_message = None
    route = "/geometry/square/"
    return API_RESPONSE(
        data=[result],
        status=status,
        code=code,
        message=message,
        error_message=error_message,
        route=route,
        timestamp=time(),
    )


@GEOMETRY_ROUTER.get("/sphere/{parameter}", status_code=status.HTTP_200_OK)
async def circle_parameter(
    parameter: str = Path(...),
    radius: float = Query(..., gt=0),
):
    result = sphere(parameter=parameter, radius=radius)
    status: str = "SUCCESS" if result is not None else "FAILURE"
    code: int = 200 if result is not None else 400
    message: str = None
    error_message = None
    route = "/geometry/sphere/"
    return API_RESPONSE(
        data=[result],
        status=status,
        code=code,
        message=message,
        error_message=error_message,
        route=route,
        timestamp=time(),
    )


@GEOMETRY_ROUTER.get("/cylinder/{parameter}", status_code=status.HTTP_200_OK)
async def circle_parameter(
    parameter: str = Path(...),
    radius: float = Query(..., gt=0),
    height: float = Query(..., gt=0),
):
    result = cylinder(radius=radius, height=height, parameter=parameter)
    status: str = "SUCCESS" if result is not None else "FAILURE"
    code: int = 200 if result is not None else 400
    message: str = None
    error_message = None
    route = "/geometry/cylinder/"
    return API_RESPONSE(
        data=[result],
        status=status,
        code=code,
        message=message,
        error_message=error_message,
        route=route,
        timestamp=time(),
    )


@GEOMETRY_ROUTER.get("/cone/{parameter}", status_code=status.HTTP_200_OK)
async def circle_parameter(
    parameter: str = Path(...),
    radius: float = Query(..., gt=0),
    height: float = Query(..., gt=0),
):
    result = cone(radius=radius, height=height, parameter=parameter)
    status: str = "SUCCESS" if result is not None else "FAILURE"
    code: int = 200 if result is not None else 400
    message: str = None
    error_message = None
    route = "/geometry/cone/"
    return API_RESPONSE(
        data=[result],
        status=status,
        code=code,
        message=message,
        error_message=error_message,
        route=route,
        timestamp=time(),
    )


@GEOMETRY_ROUTER.get("/cube/{parameter}", status_code=status.HTTP_200_OK)
async def circle_parameter(
    parameter: str = Path(...),
    side: float = Query(..., gt=0),
):
    result = cube(parameter=parameter, side=side)
    status: str = "SUCCESS" if result is not None else "FAILURE"
    code: int = 200 if result is not None else 400
    message: str = None
    error_message = None
    route = "/geometry/cube/"
    return API_RESPONSE(
        data=[result],
        status=status,
        code=code,
        message=message,
        error_message=error_message,
        route=route,
        timestamp=time(),
    )
