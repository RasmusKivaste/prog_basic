"""Tests for solution.py."""
import pytest
from solution import students_study, lottery, fruit_order


# Tests for students_study
def test_students_study__night_no_coffee():
    """Test night time (1-4) - students sleep."""
    assert students_study(1, False) == False
    assert students_study(2, False) == False
    assert students_study(3, False) == False
    assert students_study(4, False) == False
    assert students_study(1, True) == False
    assert students_study(4, True) == False


def test_students_study__morning_with_coffee():
    """Test morning/afternoon (5-17) with coffee."""
    assert students_study(5, True) == True
    assert students_study(10, True) == True
    assert students_study(17, True) == True


def test_students_study__morning_no_coffee():
    """Test morning/afternoon (5-17) without coffee."""
    assert students_study(5, False) == False
    assert students_study(10, False) == False
    assert students_study(17, False) == False


def test_students_study__evening_no_coffee():
    """Test evening/night (18-24) - coffee not needed."""
    assert students_study(18, False) == True
    assert students_study(20, False) == True
    assert students_study(24, False) == True


def test_students_study__evening_with_coffee():
    """Test evening/night (18-24) with coffee."""
    assert students_study(18, True) == True
    assert students_study(20, True) == True
    assert students_study(24, True) == True


def test_students_study__night_coffee_true():
    """Test night time (1-4) even with coffee - students sleep."""
    assert students_study(1, True) == False
    assert students_study(2, True) == False
    assert students_study(3, True) == False
    assert students_study(4, True) == False


# Tests for lottery
def test_lottery__all_fives():
    """Test when all three numbers are 5."""
    assert lottery(5, 5, 5) == 10


def test_lottery__all_same_not_five():
    """Test when all three numbers are same but not 5."""
    assert lottery(1, 1, 1) == 5
    assert lottery(2, 2, 2) == 5
    assert lottery(10, 10, 10) == 5


def test_lottery__b_and_c_different_from_a():
    """Test when both b and c are different from a."""
    assert lottery(1, 2, 3) == 1
    assert lottery(5, 2, 3) == 1
    assert lottery(10, 20, 30) == 1


def test_lottery__b_equals_a():
    """Test when b equals a."""
    assert lottery(1, 1, 2) == 0
    assert lottery(5, 5, 10) == 0


def test_lottery__c_equals_a():
    """Test when c equals a."""
    assert lottery(1, 2, 1) == 0
    assert lottery(5, 10, 5) == 0


def test_lottery__b_and_c_equal_a():
    """Test when both b and c equal a."""
    assert lottery(1, 1, 1) == 5  # All same, but not 5
    assert lottery(2, 2, 2) == 5


# Tests for fruit_order
def test_fruit_order__only_small_baskets():
    """Test with only small baskets."""
    assert fruit_order(5, 0, 3) == 3
    assert fruit_order(10, 0, 5) == 5
    assert fruit_order(2, 0, 3) == -1  # Not enough


def test_fruit_order__only_big_baskets():
    """Test with only big baskets."""
    assert fruit_order(0, 2, 10) == 0
    assert fruit_order(0, 3, 15) == 0
    assert fruit_order(0, 2, 12) == -1  # Can't make 12 with only big baskets


def test_fruit_order__big_and_small_baskets():
    """Test with both big and small baskets."""
    assert fruit_order(3, 2, 13) == 3  # 2*5 + 3*1 = 13
    assert fruit_order(5, 2, 12) == 2  # 2*5 + 2*1 = 12
    assert fruit_order(1, 2, 11) == 1  # 2*5 + 1*1 = 11


def test_fruit_order__impossible():
    """Test impossible orders."""
    assert fruit_order(2, 1, 10) == -1  # Need 5 more, but only have 2 small
    assert fruit_order(1, 1, 7) == -1  # Need 2 more, but only have 1 small


def test_fruit_order__exact_match():
    """Test exact matches."""
    assert fruit_order(0, 2, 10) == 0
    assert fruit_order(5, 0, 5) == 5
    assert fruit_order(3, 1, 8) == 3  # 1*5 + 3*1 = 8


def test_fruit_order__zero_ordered():
    """Test zero order."""
    assert fruit_order(0, 0, 0) == 0
    assert fruit_order(5, 5, 0) == 0

