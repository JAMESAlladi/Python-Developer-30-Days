# Day 11 - Else and Finally

# Example 1: try and else
try:
    number = 10 / 2

except ZeroDivisionError:
    print("Cannot divide by zero!")

else:
    print("Division successful!")
    print("Result:", number)


# Example 2: finally block
try:
    number = 10 / 0

except ZeroDivisionError:
    print("Error occurred!")

finally:
    print("Finally block executed.")


# Example 3: Complete structure
try:
    age = int("25")
    print("Age:", age)

except ValueError:
    print("Invalid age!")

else:
    print("Age entered successfully.")

finally:
    print("Program finished.")


# Example 4: Finally executes even if successful
try:
    result = 100 / 5
    print("Result:", result)

except ZeroDivisionError:
    print("Division error!")

finally:
    print("This block always executes.")
