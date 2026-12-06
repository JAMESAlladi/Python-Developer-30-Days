# Day 19 – Unit Testing with Pytest

## Overview
Today I learned about Unit Testing in Python using the Pytest framework.

Unit testing helps developers verify that individual functions and components work correctly.

## Topics Covered

### 1. Calculator Functions
- Addition
- Subtraction
- Multiplication
- Division
- Power
- Handling division by zero

### 2. First Pytest Tests
- Creating test functions
- Importing functions from another Python file
- Using the `assert` statement
- Testing expected results
- Testing exceptions

### 3. Pytest Assertions
- Equality (`==`)
- Inequality (`!=`)
- Greater than (`>`)
- Less than (`<`)
- Boolean conditions
- Membership testing
- String testing
- List length testing

### 4. Pytest Fixtures
- Understanding fixtures
- Creating reusable test data
- Using `@pytest.fixture`
- Passing fixtures into test functions

### 5. Pytest Parametrize
- Understanding `@pytest.mark.parametrize`
- Testing multiple input values
- Reducing duplicate test code
- Testing addition and multiplication
- Testing even numbers and string lengths

## Files in This Folder

| File | Description |
|---|---|
| `calculator.py` | Calculator functions |
| `test_calculator.py` | First automated tests |
| `test_assertions.py` | Assertion practice |
| `test_fixtures.py` | Fixture examples |
| `test_parametrize.py` | Parameterized tests |

## Important Pytest Concepts

- `pytest` is a Python testing framework.
- `assert` checks whether an expected condition is true.
- Fixtures provide reusable data and setup.
- Parametrize allows multiple test cases in one function.
- Test files commonly start with `test_`.

## Running Tests

Install pytest:

```bash
pip install pytest
```

Run all tests:

```bash
pytest
```

Run tests with detailed output:

```bash
pytest -v
```

**Note:** These commands must be run in a Python environment with pytest installed.

## Progress

**Day 19 completed – Unit Testing with Pytest.**

Continuing my 30-Day Python Developer Challenge.
