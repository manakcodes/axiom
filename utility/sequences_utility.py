def arithmetic_sequence(start: float, diff: float, terms: int):
    if terms <= 0:
        return None
    sequence = [start + i * diff for i in range(terms)]
    return {
        "sequence": sequence,
        "start": start,
        "difference": diff,
        "terms": terms,
        "last_term": sequence[-1],
        "sum": round(sum(sequence), 6),
        "formula": f"a(n) = {start} + (n-1) × {diff}",
    }


def geometric_sequence(start: float, ratio: float, terms: int):
    if terms <= 0 or ratio == 0:
        return None
    sequence = [start * (ratio**i) for i in range(terms)]
    return {
        "sequence": [round(x, 6) for x in sequence],
        "start": start,
        "ratio": ratio,
        "terms": terms,
        "last_term": round(sequence[-1], 6),
        "sum": round(sum(sequence), 6),
        "formula": f"a(n) = {start} × {ratio}^(n-1)",
    }


def square_numbers(n: int):
    if n <= 0:
        return None
    sequence = [i * i for i in range(1, n + 1)]
    return {
        "sequence": sequence,
        "n": n,
        "last": sequence[-1],
        "formula": "a(n) = n²",
    }


def cube_numbers(n: int):
    if n <= 0:
        return None
    sequence = [i * i * i for i in range(1, n + 1)]
    return {
        "sequence": sequence,
        "n": n,
        "last": sequence[-1],
        "formula": "a(n) = n³",
    }


def triangular_numbers(n: int):
    if n <= 0:
        return None
    sequence = [i * (i + 1) // 2 for i in range(1, n + 1)]
    return {
        "sequence": sequence,
        "n": n,
        "last": sequence[-1],
        "formula": "a(n) = n(n+1) / 2",
    }


def catalan_numbers(n: int):
    if n <= 0:
        return None
    import math

    sequence = [math.comb(2 * i, i) // (i + 1) for i in range(n)]
    return {
        "sequence": sequence,
        "n": n,
        "last": sequence[-1],
        "formula": "C(n) = (2n)! / (n+1)! × n!",
    }


def lucas_numbers(n: int):
    if n <= 0:
        return None
    if n == 1:
        return {"sequence": [2], "n": n, "last": 2}
    sequence = [2, 1]
    for i in range(2, n):
        sequence.append(sequence[-1] + sequence[-2])
    return {
        "sequence": sequence[:n],
        "n": n,
        "last": sequence[n - 1],
        "formula": "L(0)=2, L(1)=1, L(n) = L(n-1) + L(n-2)",
    }


def collatz_sequence(n: int):
    if n <= 0:
        return None
    sequence = [n]
    current = n
    while current != 1:
        if current % 2 == 0:
            current = current // 2
        else:
            current = 3 * current + 1
        sequence.append(current)
    return {
        "start": n,
        "sequence": sequence,
        "steps": len(sequence) - 1,
        "peak": max(sequence),
        "peak_step": sequence.index(max(sequence)),
    }


def collatz_steps(n: int):
    if n <= 0:
        return None
    result = collatz_sequence(n)
    return {
        "start": n,
        "steps": result["steps"],
        "peak": result["peak"],
        "peak_step": result["peak_step"],
    }
