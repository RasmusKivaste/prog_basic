"""Solution for three exercises."""


def students_study(time: int, coffee_needed: bool) -> bool:
    """
    Return True if students study in given circumstances.
    
    Students study if:
    - Evening/night (18-24): coffee not needed
    - Morning/afternoon (5-17): coffee needed
    - Night (1-4): students sleep, return False
    """
    # Night time - students sleep
    if 1 <= time <= 4:
        return False
    
    # Evening/night (18-24) - coffee not needed
    if 18 <= time <= 24:
        return True
    
    # Morning/afternoon (5-17) - coffee needed
    if 5 <= time <= 17:
        return coffee_needed
    
    return False


def lottery(a: int, b: int, c: int) -> int:
    """
    Return Lottery victory result 10, 5, 1, or 0 according to input values.
    
    - If all three numbers are 5: return 10
    - If all three numbers are same (but not 5): return 5
    - If both b and c are different from a: return 1
    - Otherwise (if b or c equals a): return 0
    """
    # All three are 5
    if a == 5 and b == 5 and c == 5:
        return 10
    
    # All three are same (but not 5)
    if a == b == c:
        return 5
    
    # Both b and c are different from a
    if b != a and c != a:
        return 1
    
    # Otherwise (b or c equals a)
    return 0


def fruit_order(small_baskets: int, big_baskets: int, ordered_amount: int) -> int:
    """
    Return number of small fruit baskets if it's possible to finish the order, otherwise return -1.
    
    Small basket = 1 kg
    Big basket = 5 kg
    Big baskets are used first.
    """
    # Use big baskets first
    # Calculate how many big baskets we can use (max we have or max we need)
    max_big_needed = ordered_amount // 5
    big_used = min(max_big_needed, big_baskets)
    
    # Calculate remaining amount after using big baskets
    remaining = ordered_amount - (big_used * 5)
    
    # Check if we can cover remaining with small baskets
    if remaining <= small_baskets:
        return remaining
    else:
        return -1

