from axiom.utility.utility import math


def get_sum_of_digits(num: int) -> int:
    """`RETURNS` the sum of the digits of a number passed to it"""
    normalized_num: int = abs(num)
    sum_of_digits: int = 0

    while normalized_num != 0:
        last_digit = normalized_num % 10
        sum_of_digits += last_digit
        normalized_num //= 10

    return sum_of_digits


def get_reverse_number(num: int) -> int:
    """`RETURNS` the reverse of a number passed to it"""
    return int((str(num))[::-1])


def check_niven(num: int) -> bool:
    """`CHECKS` if a number passed to it is a `NIVEN` number or NOT"""
    return ((int)(num) // get_sum_of_digits((num))) == 0


def check_palindrome(num: int) -> bool:
    """`CHECKS` if the number passed to it is a `PALINDROME NUMBER` or NOT"""
    return num == get_reverse_number(num)


def check_armstrong(num: int) -> bool:
    """`CHECKS` if a number is a `ARMSTRONG NUMBER` of NOT"""
    normalized_num: int = abs(num)
    sum_of_digits = get_sum_of_digits(num)
    number_of_digits: int = 0

    while num != 0:
        number_of_digits += 1
        num //= 10

    palindrome_sum: int = 0

    while normalized_num != 0:
        last_digit = normalized_num % 10
        palindrome_sum += last_digit**number_of_digits
        normalized_num //= 10

    return palindrome_sum == sum_of_digits


def is_prime(num: int) -> bool | None:
    """`CHECKS` if the number passed to it is `PRIME` or NOT"""
    if num <= 1:
        return None

    if num <= 3:
        return True

    if num % 2 == 0 or num % 3 == 0:
        return False

    k: int = 1

    while (6 * k - 1) * (6 * k - 1) <= num:
        if (6 * k - 1) % num == 0 or (6 * k + 1) % num == 0:
            return False
        k += 1
    return True


def get_n_fibonacci(n: int) -> int | None:
    if n < 0:
        return None

    phi = (1 + math.sqrt(5)) / 2

    # We use round() because floating point math can be slightly off
    fib_n = (phi**n) / math.sqrt(5)

    return round(fib_n)
