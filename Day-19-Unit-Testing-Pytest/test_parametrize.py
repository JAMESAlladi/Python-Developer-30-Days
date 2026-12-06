# Day 19 - Pytest Parametrize

import pytest


# 1. Testing addition with multiple inputs
@pytest.mark.parametrize(
    "a, b, expected",
    [
        (2, 3, 5),
        (10, 5, 15),
        (20, 30, 50),
        (-10, 5, -5),
        (0, 0, 0)
    ]
)
def test_addition(a, b, expected):
    assert a + b == expected


# 2. Testing multiplication
@pytest.mark.parametrize(
    "a, b, expected",
    [
        (2, 3, 6),
        (4, 5, 20),
        (10, 10, 100),
        (0, 5, 0)
    ]
)
def test_multiplication(a, b, expected):
    assert a * b == expected


# 3. Testing even numbers
@pytest.mark.parametrize(
    "number",
    [2, 4, 6, 8, 10]
)
def test_even_numbers(number):
    assert number % 2 == 0


# 4. Testing string lengths
@pytest.mark.parametrize(
    "text, expected",
    [
        ("Python", 6),
        ("Java", 4),
        ("HTML", 4),
        ("AI", 2)
    ]
)
def test_string_length(text, expected):
    assert len(text) == expected
