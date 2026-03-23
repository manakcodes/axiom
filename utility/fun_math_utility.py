import math
from decimal import Decimal, getcontext


def magic_square(n: int):
    if n < 3 or n % 2 == 0:
        return None

    square = [[0] * n for _ in range(n)]
    row, col = 0, n // 2

    for num in range(1, n * n + 1):
        square[row][col] = num
        new_row = (row - 1) % n
        new_col = (col + 1) % n
        if square[new_row][new_col]:
            row = (row + 1) % n
        else:
            row, col = new_row, new_col

    magic_sum = n * (n * n + 1) // 2

    return {
        "n": n,
        "square": square,
        "magic_sum": magic_sum,
        "note": f"Every row, column and diagonal sums to {magic_sum}",
    }


def fizzbuzz(limit: int = 100):
    if limit <= 0:
        return None
    results = []
    for i in range(1, limit + 1):
        if i % 15 == 0:
            results.append("FizzBuzz")
        elif i % 3 == 0:
            results.append("Fizz")
        elif i % 5 == 0:
            results.append("Buzz")
        else:
            results.append(str(i))
    return {
        "limit": limit,
        "results": results,
    }


def fizzbuzz_custom(limit: int, rules: list[dict]):

    if limit <= 0 or not rules:
        return None

    for rule in rules:
        if "divisor" not in rule or "word" not in rule:
            return None
        if rule["divisor"] <= 0:
            return None

    results = []
    for i in range(1, limit + 1):
        output = ""
        for rule in rules:
            if i % rule["divisor"] == 0:
                output += rule["word"]
        results.append(output if output else str(i))

    return {
        "limit": limit,
        "rules": rules,
        "results": results,
    }


def pi_digits(n: int = 100):
    if n <= 0 or n > 10000:
        return None
    getcontext().prec = n + 10

    def arccot(x, unity):
        xpower = unity // x
        result = xpower
        sign = -1
        divisor = 3
        while True:
            xpower //= x * x
            term = xpower // divisor
            if not term:
                break
            result += sign * term
            sign *= -1
            divisor += 2
        return result

    unity = 10 ** (n + 10)
    pi_int = 4 * (4 * arccot(5, unity) - arccot(239, unity))
    pi_str = str(pi_int)

    digits = "3." + pi_str[1:n]

    return {
        "digits": digits,
        "n": n,
        "without_point": pi_str[:n],
    }


def e_digits(n: int = 100):
    if n <= 0 or n > 10000:
        return None
    getcontext().prec = n + 10

    e = Decimal(0)
    factorial = Decimal(1)
    for k in range(n + 20):
        if k == 0:
            e += Decimal(1)
        else:
            factorial *= k
            e += Decimal(1) / factorial

    e_str = str(e)[: n + 1]

    return {
        "digits": e_str,
        "n": n,
    }


def _sum_of_squared_digits(n: int) -> int:
    return sum(int(d) ** 2 for d in str(n))


def is_happy(n: int):
    if n <= 0:
        return None
    seen = set()
    current = n
    while current != 1:
        if current in seen:
            return {
                "number": n,
                "is_happy": False,
                "cycle": sorted(seen),
            }
        seen.add(current)
        current = _sum_of_squared_digits(current)
    return {
        "number": n,
        "is_happy": True,
        "steps": len(seen),
    }


def generate_happy(limit: int = 100):
    if limit <= 0:
        return None
    happy = [n for n in range(1, limit + 1) if is_happy(n)["is_happy"]]
    return {
        "limit": limit,
        "count": len(happy),
        "numbers": happy,
    }


def is_automorphic(n: int):
    if n < 0:
        return None
    square = n * n
    digits = len(str(n))
    last_digits = square % (10**digits)
    return {
        "number": n,
        "square": square,
        "is_automorphic": last_digits == n,
        "note": f"{n}² = {square} ends in {last_digits}",
    }


def is_kaprekar(n: int):
    if n <= 0:
        return None
    square = n * n
    sq_str = str(square)
    digits_n = len(str(n))

    # split square into two parts
    right = square % (10**digits_n)
    left = square // (10**digits_n)

    is_kap = (left + right == n) and left > 0

    return {
        "number": n,
        "square": square,
        "left_part": left,
        "right_part": right,
        "sum": left + right,
        "is_kaprekar": is_kap,
    }


def kaprekar_routine(n: int):

    if n <= 0 or n > 9999:
        return None

    if len(set(str(n).zfill(4))) == 1:
        return None

    steps = []
    current = n
    max_iter = 20

    for _ in range(max_iter):
        digits = sorted(str(current).zfill(4))
        ascending = int("".join(digits))
        descending = int("".join(reversed(digits)))
        result = descending - ascending

        steps.append(
            {
                "current": current,
                "descending": descending,
                "ascending": ascending,
                "result": result,
            }
        )

        if result == 6174:
            break
        current = result

    return {
        "start": n,
        "steps": steps,
        "step_count": len(steps),
        "reached": 6174,
    }


def generate_narcissistic(digits: int = 3):
    if digits <= 0 or digits > 7:
        return None
    start = 10 ** (digits - 1)
    end = 10**digits
    numbers = [
        n for n in range(start, end) if sum(int(d) ** digits for d in str(n)) == n
    ]
    return {
        "digits": digits,
        "count": len(numbers),
        "numbers": numbers,
    }


def _is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n < 4:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True


def goldbachs(n: int):
    if n <= 2 or n % 2 != 0:
        return None

    pairs = []
    for i in range(2, n // 2 + 1):
        if _is_prime(i) and _is_prime(n - i):
            pairs.append((i, n - i))

    return {
        "number": n,
        "pairs": pairs,
        "total_pairs": len(pairs),
        "simplest_pair": pairs[0] if pairs else None,
    }
