"""Recursion exercises."""


def loop_reverse(s: str) -> str:
    """Reverse a string using a loop."""
    result = ""
    for i in range(len(s) - 1, -1, -1):
        result += s[i]
    return result


def recursive_reverse(s: str) -> str:
    """Reverse a string recursively."""
    if len(s) <= 1:
        return s
    return s[-1] + recursive_reverse(s[:-1])


def loop_sum(n: int) -> int:
    """Sum all integers from 0 to n (inclusive) using a loop."""
    total = 0
    for i in range(n + 1):
        total += i
    return total


def recursive_sum(n: int) -> int:
    """Sum all integers from 0 to n (inclusive) recursively."""
    if n <= 0:
        return n
    return n + recursive_sum(n - 1)


def sum_digits_recursive(n: int) -> int:
    """Find the sum of digits of a number recursively."""
    if n < 10:
        return n
    return n % 10 + sum_digits_recursive(n // 10)


def pair_star_recursive(s: str) -> str:
    """Add star between adjacent identical characters recursively."""
    if len(s) <= 1:
        return s
    if s[0] == s[1]:
        return s[0] + "*" + pair_star_recursive(s[1:])
    return s[0] + pair_star_recursive(s[1:])
