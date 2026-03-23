from math import pi, sqrt
from typing import Callable


def circle(parameter: str = "area", radius: float = 1.0000) -> float | None:
    normalized_parameter: str = parameter.strip().casefold()

    if normalized_parameter not in ("area", "circumference") or radius < 0:
        return None

    return (
        round((pi * radius * radius), 4)
        if normalized_parameter == "area"
        else round((2 * pi * radius), 4)
    )


def rectangle(
    parameter: str = "area", length: float = 1.0000, breadth: float = 1.0000
) -> float | None:
    normalized_parameter: str = parameter.strip().casefold()

    if normalized_parameter not in ("area", "perimeter") or length < 0 or breadth < 0:
        return None

    return (
        round((length * breadth), 4)
        if normalized_parameter == "area"
        else round((2 * (length + breadth)), 4)
    )


def triangle(
    parameter: str = "area", a: float = 1.0000, b: float = 1.0000, c: float = 1.0000
):
    norm_param: str = parameter.strip().casefold()

    if norm_param not in ("area", "perimeter") or a < 0 or b < 0 or c < 0:
        return None

    if norm_param == "perimeter":
        return a + b + c

    semi_perimeter: float = (a + b + c) / 2

    area: float = sqrt(
        semi_perimeter
        * (semi_perimeter - a)
        * (semi_perimeter - b)
        * (semi_perimeter - c)
    )
    return area


def square(parameter: str = "area", side: float = 1.0000) -> float | None:
    normalized_parameter: str = parameter.strip().casefold()

    if normalized_parameter not in ("area", "perimeter") or side < 0:
        return None

    return (
        round((side * side), 4)
        if normalized_parameter == "area"
        else round((4 * side), 4)
    )


def sphere(parameter: str = "volume", radius: float = 1.0000) -> float | None:
    norm_param: str = parameter.strip().casefold()

    if norm_param not in ("surface_area", "volume") or radius < 0:
        return None

    surface_area: Callable[[float], float] = lambda r: (4 * pi * r**2)
    volume: Callable[[float], float] = lambda r: ((4 / 3) * (pi) * (r**3))

    return (
        round(surface_area(radius), 4)
        if norm_param == "surface_area"
        else round(volume(radius), 4)
    )


def cone(
    parameter: str = "volume", radius: float = 1.0000, height: float = 1.0000
) -> float | None:
    norm_param: str = parameter.strip().casefold()

    if (
        norm_param not in ("total_surface_area", "lateral_surface_area", "volume")
        or radius < 0
        or height < 0
    ):
        return None

    slant_height: float = sqrt(radius**2 + height**2)

    lsa: Callable[[float, float], float] = lambda r, l: pi * r * l
    tsa: Callable[[float, float], float] = lambda r, l: pi * r(l + r)
    vol: Callable[[float, float], float] = lambda r, h: ((1 / 3) * (pi) * (r**2) * (h))

    if norm_param == "lateral_surface_area":
        return round(lsa(radius, slant_height), 4)

    elif norm_param == "total_surface_area":
        return round(tsa(radius, slant_height), 4)

    return round(vol(radius, height), 4)


def cylinder(
    parameter: str = "volume", radius: float = 1.0000, height: float = 1.0000
) -> float | None:
    norm_param: str = parameter.strip().casefold()

    if (
        norm_param not in ("total_surface_area", "lateral_surface_area", "volume")
        or radius < 0
        or height < 0
    ):
        return None

    lsa: Callable[[float, float], float] = lambda r, h: 2 * pi * r * h
    tsa: Callable[[float, float], float] = lambda h, r: (2 * pi * r) * (h + r)
    vol: Callable[[float, float], float] = lambda r, h: (pi * (r**2) * h)

    if norm_param == "lateral_surface_area":
        return lsa(radius, height)
    elif norm_param == "total_surface_area":
        return tsa(height, radius)
    return vol(radius, height)


def cube(parameter: str = "volume", side: float = 1.0000) -> float | None:
    norm_param: str = parameter.strip().casefold()

    if (
        norm_param not in ("total_surface_area", "lateral_surface_area", "volume")
        or side < 0
    ):
        return None

    lsa: Callable[[float], float] = lambda s: 4 * (s**2)

    tsa: Callable[[float], float] = lambda s: 6 * (s**2)

    vol: Callable[[float], float] = lambda s: s**3

    if norm_param == "lateral_surface_area":
        return lsa(side)
    elif norm_param == "total_surface_area":
        return tsa(side)
    return vol(side)


def cuboid(
    parameter: str = "volume",
    length: float = 1.0000,
    width: float = 1.0000,
    height: float = 1.0000,
) -> float | None:
    norm_param: str = parameter.strip().casefold()

    if norm_param not in (
        "total_surface_area",
        "lateral_surface_area",
        "volume",
    ) or any(dim < 0 for dim in (length, width, height)):
        return None

    lsa: Callable[[float, float, float], float] = lambda l, w, h: 2 * h * (l + w)

    tsa: Callable[[float, float, float], float] = lambda l, w, h: 2 * (
        l * w + w * h + h * l
    )

    vol: Callable[[float, float, float], float] = lambda l, w, h: l * w * h

    if norm_param == "lateral_surface_area":
        return lsa(length, width, height)
    elif norm_param == "total_surface_area":
        return tsa(length, width, height)
    return vol(length, width, height)
