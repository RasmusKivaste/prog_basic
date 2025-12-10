"""Set exercises."""


def create_set_from_numbers(a: int, b: int, c: int) -> set:
    """Create a set from three numbers."""
    return {a, b, c}


def add_one(numbers: set) -> set:
    """Add one to each number in the set."""
    return {num + 1 for num in numbers}


def remove_six(numbers: set) -> set:
    """Remove all sixes from the set."""
    return numbers - {6}


def convert_to_set(lst: list) -> set:
    """Convert a list to a set."""
    return set(lst)


def count_unique_elements(lst: list) -> int:
    """Count unique elements in a list."""
    return len(set(lst))


def common_characters_in_words(word1: str, word2: str) -> set:
    """Return common characters in two words."""
    return set(word1) & set(word2)


def exam_conditions_not_met(test1: list, test2: list) -> set:
    """Return names that cannot take the exam (not in both lists)."""
    set1 = set(test1)
    set2 = set(test2)
    passed_both = set1 & set2
    all_students = set1 | set2
    return all_students - passed_both


def uninvited_friends_count(friends: list, invited: list) -> int:
    """Count friends who were not invited."""
    friends_set = set(friends)
    invited_set = set(invited)
    return len(friends_set - invited_set)


def contains_duplicates(lst: list) -> bool:
    """Check if list contains duplicates."""
    return len(lst) != len(set(lst))


def find_numbers_divisible_by_3(numbers: list) -> list:
    """Return numbers divisible by 3."""
    return [num for num in numbers if num % 3 == 0]
