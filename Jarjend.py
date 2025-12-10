"""List exercises."""


def create_list_of_two_elements(a, b) -> list:
    """Create a list with two elements."""
    return [a, b]


def create_list_with_edge_elements(lst: list) -> list:
    """Create a list with first and last elements."""
    return [lst[0], lst[-1]]


def get_middle_element_of_list(lst: list):
    """Get the middle element of a list with odd number of elements."""
    middle_index = len(lst) // 2
    return lst[middle_index]


def get_middle_part_of_list(lst: list) -> list:
    """Get list without first and last elements."""
    return lst[1:-1]


def create_new_list_with_added_number(lst: list, num: int) -> list:
    """Create a new list with added number."""
    return lst + [num]


def swap_edge_elements(lst: list) -> list:
    """Swap first and last elements of a list."""
    result = lst.copy()
    result[0], result[-1] = result[-1], result[0]
    return result


def add_element_in_position(lst: list, element, position: int) -> list:
    """Add element at given position."""
    result = lst.copy()
    result.insert(position, element)
    return result


def get_repeated_list(lst: list, n: int) -> list:
    """Repeat list n times."""
    return lst * n


def remove_first_element_from_list(lst: list) -> None:
    """Remove first element from list."""
    lst.pop(0)


def reverse_list(lst: list) -> list:
    """Reverse a list."""
    return lst[::-1]
