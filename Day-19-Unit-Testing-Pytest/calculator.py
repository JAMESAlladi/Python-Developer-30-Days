# Day 19 - Unit Testing with Pytest
# Calculator Functions

# 1. Addition
def add(a, b):
    return a + b


# 2. Subtraction
def subtract(a, b):
    return a - b


# 3. Multiplication
def multiply(a, b):
    return a * b


# 4. Division
def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


# 5. Power
def power(a, b):
    return a ** b


# 6. Example function calls
print("Addition:", add(10, 5))
print("Subtraction:", subtract(10, 5))
print("Multiplication:", multiply(10, 5))
print("Division:", divide(10, 5))
print("Power:", power(2, 3))
