# Day 11 - Handling Multiple Exceptions

# Example 1: ValueError
try:
    age = int("twenty")
    print("Age:", age)

except ValueError:
    print("Error: Please enter a valid number.")


# Example 2: ZeroDivisionError
try:
    number = 10 / 0
    print("Result:", number)

except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")


# Example 3: IndexError
try:
    fruits = ["Apple", "Banana", "Mango"]
    print(fruits[10])

except IndexError:
    print("Error: List index is out of range.")


# Example 4: KeyError
try:
    student = {"name": "James", "age": 24}
    print(student["city"])

except KeyError:
    print("Error: Dictionary key does not exist.")


# Example 5: Multiple exception types in one block
try:
    number = int(input("Enter a number: "))
    result = 100 / number
    print("Result:", result)

except ValueError:
    print("Error: Enter numbers only.")

except ZeroDivisionError:
    print("Error: Number cannot be zero.")
