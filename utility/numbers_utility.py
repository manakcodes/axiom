import math


def is_prime(n: int):
    if n < 2:
        return {"number": n, "is_prime": False}
    if n < 4:
        return {"number": n, "is_prime": True}
    if n % 2 == 0 or n % 3 == 0:
        return {"number": n, "is_prime": False}
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return {"number": n, "is_prime": False}
        i += 6
    return {"number": n, "is_prime": True}


def generate_primes(limit: int):
    if limit < 2:
        return None
    sieve = [True] * (limit + 1)
    sieve[0] = sieve[1] = False
    for i in range(2, int(limit**0.5) + 1):
        if sieve[i]:
            for j in range(i * i, limit + 1, i):
                sieve[j] = False
    primes = [i for i, v in enumerate(sieve) if v]
    return {"limit": limit, "primes": primes, "count": len(primes)}


def nth_prime(n: int):
    if n <= 0:
        return None
    count, num = 0, 1
    while count < n:
        num += 1
        if is_prime(num)["is_prime"]:
            count += 1
    return {"n": n, "prime": num}


def next_prime(n: int):
    if n <= 0:
        return None
    candidate = n + 1
    while not is_prime(candidate)["is_prime"]:
        candidate += 1
    return {"after": n, "next_prime": candidate}


def prime_factors(n: int):
    if n < 2:
        return None
    factors = []
    d = 2
    original = n
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1
    if n > 1:
        factors.append(n)
    from collections import Counter

    freq = Counter(factors)
    notation = " × ".join(
        f"{base}^{exp}" if exp > 1 else str(base) for base, exp in sorted(freq.items())
    )
    return {
        "number": original,
        "factors": factors,
        "notation": notation,
        "unique": sorted(freq.keys()),
    }


def fibonacci_nth(n: int):
    if n <= 0:
        return None
    a, b = 0, 1
    for _ in range(n - 1):
        a, b = b, a + b
    return {"n": n, "fibonacci": a}


def fibonacci_series(n: int):
    if n <= 0:
        return None
    series = []
    a, b = 0, 1
    for _ in range(n):
        series.append(a)
        a, b = b, a + b
    return {"n": n, "series": series}


def is_fibonacci(n: int):
    if n < 0:
        return None

    def is_perfect_square(x):
        s = int(x**0.5)
        return s * s == x

    result = is_perfect_square(5 * n * n + 4) or is_perfect_square(5 * n * n - 4)
    return {"number": n, "is_fibonacci": result}


def factorial(n: int):
    if n < 0:
        return None
    result = math.factorial(n)
    return {"n": n, "factorial": result}


def gcd(a: int, b: int):
    if a <= 0 or b <= 0:
        return None
    result = math.gcd(a, b)
    return {"a": a, "b": b, "gcd": result}


def lcm(a: int, b: int):
    if a <= 0 or b <= 0:
        return None
    result = math.lcm(a, b)
    return {"a": a, "b": b, "lcm": result}


def is_armstrong(n: int):
    if n < 0:
        return None
    digits = len(str(n))
    result = sum(int(d) ** digits for d in str(n)) == n
    return {"number": n, "is_armstrong": result, "digits": digits}


def generate_armstrong(limit: int):
    if limit <= 0:
        return None
    numbers = [n for n in range(limit + 1) if is_armstrong(n)["is_armstrong"]]
    return {"limit": limit, "count": len(numbers), "numbers": numbers}


def is_perfect(n: int):
    if n <= 0:
        return None
    divisors = [i for i in range(1, n) if n % i == 0]
    result = sum(divisors) == n
    return {"number": n, "is_perfect": result, "divisors": divisors}


def generate_perfect(limit: int):
    if limit <= 0:
        return None
    numbers = [n for n in range(1, limit + 1) if is_perfect(n)["is_perfect"]]
    return {"limit": limit, "count": len(numbers), "numbers": numbers}


def is_palindrome_number(n: int):
    if n < 0:
        return None
    s = str(n)
    result = s == s[::-1]
    return {"number": n, "is_palindrome": result}


def is_abundant(n: int):
    if n <= 0:
        return None
    divisors = [i for i in range(1, n) if n % i == 0]
    total = sum(divisors)
    result = total > n
    return {
        "number": n,
        "is_abundant": result,
        "divisors": divisors,
        "divisor_sum": total,
    }


def is_harshad(n: int):
    if n <= 0:
        return None
    digit_sum = sum(int(d) for d in str(n))
    result = n % digit_sum == 0
    return {
        "number": n,
        "digit_sum": digit_sum,
        "is_harshad": result,
        "note": (
            f"{n} ÷ {digit_sum} = {n // digit_sum}"
            if result
            else f"{n} is not divisible by {digit_sum}"
        ),
    }
