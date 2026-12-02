# Day 12 - Custom Python Modules

# Creating reusable functions

def greet(name):
    return f"Welcome, {name}!"


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return "Cannot divide by zero"
    return a / b


# Using the functions

print(greet("James"))

print("Addition:", add(20, 10))
print("Subtraction:", subtract(20, 10))
print("Multiplication:", multiply(20, 10))
print("Division:", divide(20, 10))
print("Division by zero:", divide(20, 0))


# Module information

print("Module name:", __name__)
