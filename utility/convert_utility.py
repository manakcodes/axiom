import math


def decimal_to_binary(n: int):
    if n < 0:
        return None
    result = bin(n)[2:]
    return {
        "decimal": n,
        "binary": result,
        "bits": len(result),
        "grouped": " ".join(result[i : i + 4] for i in range(0, len(result), 4)),
    }


def decimal_to_hex(n: int):
    if n < 0:
        return None
    result = hex(n)[2:].upper()
    return {
        "decimal": n,
        "hex": result,
        "prefixed": f"0x{result}",
    }


def decimal_to_octal(n: int):
    if n < 0:
        return None
    result = oct(n)[2:]
    return {
        "decimal": n,
        "octal": result,
        "prefixed": f"0o{result}",
    }


def binary_to_decimal(n: str):
    if not n or not all(c in "01" for c in n):
        return None
    result = int(n, 2)
    return {
        "binary": n,
        "decimal": result,
    }


def hex_to_decimal(n: str):
    try:
        n = n.upper().replace("0X", "")
        result = int(n, 16)
        return {
            "hex": n,
            "decimal": result,
        }
    except ValueError:
        return None


def octal_to_decimal(n: str):
    if not n or not all(c in "01234567" for c in n):
        return None
    result = int(n, 8)
    return {
        "octal": n,
        "decimal": result,
    }


ROMAN_VALUES = [
    (1000, "M"),
    (900, "CM"),
    (500, "D"),
    (400, "CD"),
    (100, "C"),
    (90, "XC"),
    (50, "L"),
    (40, "XL"),
    (10, "X"),
    (9, "IX"),
    (5, "V"),
    (4, "IV"),
    (1, "I"),
]


def decimal_to_roman(n: int):
    if n <= 0 or n > 3999:
        return None
    result = ""
    for value, numeral in ROMAN_VALUES:
        while n >= value:
            result += numeral
            n -= value
    return {
        "decimal": n,
        "roman": result,
    }


def roman_to_decimal(r: str):
    if not r:
        return None
    roman_map = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
    r = r.upper().strip()
    result = 0
    prev = 0

    for char in reversed(r):
        if char not in roman_map:
            return None
        value = roman_map[char]
        if value < prev:
            result -= value
        else:
            result += value
        prev = value

    verify = decimal_to_roman(result)
    if verify is None or verify["roman"] != r:
        return None

    return {
        "roman": r,
        "decimal": result,
    }


def degrees_to_radians(d: float):
    if d is None:
        return None
    result = math.radians(d)
    return {
        "degrees": d,
        "radians": round(result, 10),
        "radians_pi": f"{round(d / 180, 6)}π",
    }


def radians_to_degrees(r: float):
    if r is None:
        return None
    result = math.degrees(r)
    return {
        "radians": r,
        "degrees": round(result, 10),
    }
