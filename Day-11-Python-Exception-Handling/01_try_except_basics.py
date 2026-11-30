# Day 11 - Python Exception Handling Basics

# Example 1: Handling division by zero
try:
    result = 10 / 0
    print("Result:", result)

except ZeroDivisionError:
    print("Error: Cannot divide by zero!")


# Example 2: Handling invalid input conversion
try:
    number = int("hello")
    print("Number:", number)

except ValueError:
    print("Error: Invalid number conversion!")


# Example 3: Handling an exception
try:
    numbers = [10, 20, 30]
    print(numbers[5])

except IndexError:
    print("Error: Index does not exist!")


# Example 4: A successful operation
try:
    result = 10 / 2
    print("Successful result:", result)

except ZeroDivisionError:
    print("Division error occurred!")
