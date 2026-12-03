# Day 12 - Coding Challenges
# Topic: Exception Handling


# Challenge 1: Safe Integer Input

try:
    age = int(input("Enter your age: "))
    print("Your age is:", age)

except ValueError:
    print("Please enter a valid integer.")


# Challenge 2: Safe Division

try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    result = a / b
    print("Division result:", result)

except ZeroDivisionError:
    print("Cannot divide by zero.")

except ValueError:
    print("Please enter valid numbers.")


# Challenge 3: List Index Handling

numbers = [10, 20, 30, 40, 50]

try:
    index = int(input("Enter list index (0-4): "))
    print("Value:", numbers[index])

except ValueError:
    print("Please enter a valid integer.")

except IndexError:
    print("Index is out of range.")

finally:
    print("Coding challenges completed.")
