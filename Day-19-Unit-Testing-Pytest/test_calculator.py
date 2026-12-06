# Day 19 - First Pytest Tests

from calculator import add, subtract, multiply, divide


# Test 1: Addition
def test_addition():
    assert add(10, 5) == 15


# Test 2: Subtraction
def test_subtraction():
    assert subtract(10, 5) == 5


# Test 3: Multiplication
def test_multiplication():
    assert multiply(10, 5) == 50


# Test 4: Division
def test_division():
    assert divide(10, 5) == 2


# Test 5: Division by zero
def test_division_by_zero():
    try:
        divide(10, 0)
    except ValueError:
        assert True
    else:
        assert False, "Expected ValueError"


# Test 6: Addition with negative numbers
def test_negative_numbers():
    assert add(-10, 5) == -5
