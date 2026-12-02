# Day 12 - Python Modules Coding Challenges

# Challenge 1: Create a function to calculate square
def square(number):
    return number ** 2

print("Challenge 1:", square(5))


# Challenge 2: Calculate factorial using math module
import math

number = 5
print("Challenge 2:", math.factorial(number))


# Challenge 3: Generate a random number
import random

random_number = random.randint(1, 100)
print("Challenge 3:", random_number)


# Challenge 4: Create a calculator module-style function
def calculator(a, b, operation):

    if operation == "add":
        return a + b

    elif operation == "subtract":
        return a - b

    elif operation == "multiply":
        return a * b

    elif operation == "divide":
        if b == 0:
            return "Cannot divide by zero"
        return a / b

    else:
        return "Invalid operation"


print("Challenge 4:", calculator(20, 10, "add"))


# Challenge 5: Create a reusable greeting function
def greeting(name):
    return f"Hello {name}, welcome to Python!"

print("Challenge 5:", greeting("James"))
