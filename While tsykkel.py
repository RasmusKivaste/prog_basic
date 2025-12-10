"""While loop exercises."""
import random


def make_hola_string(count: int) -> str:
    """
    Make hola string.
    
    print(make_hola_string(3)) => "holaholahola"
    print(make_hola_string(0)) => ""
    """
    result = ""
    while count > 0:
        result += "hola"
        count -= 1
    return result


def generate_string_with_random_length(threshold: float) -> str:
    """
    Generate a string of "-" until random numbers is below threshold.
    
    Use random.random() to generate a random float.
    If the random number is below threshold, add "-" to result.
    If the random number is greater or equal to the threshold, finish the loop.

    generate_string_with_random_length(0.9) => "-----" (result can vary)
    generate_string_with_random_length(0.5) => "-" (usually empty or 1 minus)
    """
    result = ""
    while random.random() < threshold:
        result += "-"
    return result
