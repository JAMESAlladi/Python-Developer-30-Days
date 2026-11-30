# Day 11 - Exception Handling Coding Challenges


# Challenge 1: Safe Division
def safe_division(a, b):
    try:
        return a / b

    except ZeroDivisionError:
        return "Error: Cannot divide by zero."


print("Challenge 1:", safe_division(10, 2))
print("Challenge 1:", safe_division(10, 0))


# Challenge 2: Convert String to Integer
def convert_to_integer(value):
    try:
        return int(value)

    except ValueError:
        return "Error: Invalid integer."


print("Challenge 2:", convert_to_integer("100"))
print("Challenge 2:", convert_to_integer("Python"))


# Challenge 3: Safe List Access
def get_element(items, index):
    try:
        return items[index]

    except IndexError:
        return "Error: Index out of range."


numbers = [10, 20, 30, 40]

print("Challenge 3:", get_element(numbers, 1))
print("Challenge 3:", get_element(numbers, 10))


# Challenge 4: Age Validation
def validate_age(age):
    try:
        if age < 18:
            raise ValueError("Age must be 18 or above.")

        return "Age is valid."

    except ValueError as error:
        return str(error)


print("Challenge 4:", validate_age(25))
print("Challenge 4:", validate_age(15))


# Challenge 5: Simple Calculator
def calculator(a, b, operator):
    try:
        if operator == "+":
            return a + b

        elif operator == "-":
            return a - b

        elif operator == "*":
            return a * b

        elif operator == "/":
            return a / b

        else:
            raise ValueError("Invalid operator.")

    except ZeroDivisionError:
        return "Error: Division by zero."

    except ValueError as error:
        return str(error)


print("Challenge 5:", calculator(10, 5, "+"))
print("Challenge 5:", calculator(10, 0, "/"))
print("Challenge 5:", calculator(10, 5, "%"))
