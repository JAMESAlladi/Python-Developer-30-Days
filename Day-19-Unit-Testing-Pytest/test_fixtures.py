# Day 19 - Pytest Fixtures

import pytest


# 1. Creating a fixture
@pytest.fixture
def student():
    return {
        "name": "James",
        "age": 24,
        "course": "Python Developer"
    }


# 2. Testing student name
def test_student_name(student):
    assert student["name"] == "James"


# 3. Testing student age
def test_student_age(student):
    assert student["age"] == 24


# 4. Testing student course
def test_student_course(student):
    assert student["course"] == "Python Developer"


# 5. Creating a list fixture
@pytest.fixture
def numbers():
    return [10, 20, 30, 40, 50]


# 6. Testing list length
def test_numbers_length(numbers):
    assert len(numbers) == 5


# 7. Testing list sum
def test_numbers_sum(numbers):
    assert sum(numbers) == 150


# 8. Testing maximum value
def test_maximum_number(numbers):
    assert max(numbers) == 50
