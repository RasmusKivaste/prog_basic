"""Tuple exercises."""


def get_sum_and_diff(a: int, b: int) -> tuple:
    """Return sum and difference of two numbers."""
    return a + b, a - b


def create_tuple_from_two_numbers(a: int, b: int) -> tuple:
    """Create tuple from two numbers."""
    if a == b:
        return (a,)
    return (a, b)


def create_tuple_up_to_n(n: int) -> tuple:
    """Create tuple with numbers from 0 to n."""
    if n < 0:
        return ()
    return tuple(range(n + 1))


def merge_tuples(tuple1: tuple, tuple2: tuple) -> tuple:
    """Merge two tuples."""
    return tuple1 + tuple2


def remove_odd_numbers(numbers: tuple) -> tuple:
    """Remove odd numbers from tuple."""
    return tuple(num for num in numbers if num % 2 == 0)


def insert_tuple_inside_tuple(outer: tuple, position: int, inner: tuple) -> tuple:
    """Insert inner tuple into outer tuple at given position."""
    outer_list = list(outer)
    outer_list[position:position] = list(inner)
    return tuple(outer_list)
