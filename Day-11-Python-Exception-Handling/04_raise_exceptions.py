# Day 11 - Raising Exceptions

# Example 1: Validate age
def check_age(age):
    if age < 18:
        raise ValueError("Age must be at least 18.")

    print("Age verified successfully.")


try:
    check_age(15)

except ValueError as error:
    print("Error:", error)


# Example 2: Validate positive number
def check_positive(number):
    if number <= 0:
        raise ValueError("Number must be positive.")

    return number


try:
    result = check_positive(-5)
    print("Valid number:", result)

except ValueError as error:
    print("Error:", error)


# Example 3: Validate username
def validate_username(username):
    if len(username) < 5:
        raise ValueError("Username must contain at least 5 characters.")

    return "Username is valid."


try:
    print(validate_username("James"))

except ValueError as error:
    print("Error:", error)


# Example 4: Validate salary
def validate_salary(salary):
    if salary < 0:
        raise ValueError("Salary cannot be negative.")

    return salary


try:
    salary = validate_salary(-1000)
    print("Salary:", salary)

except ValueError as error:
    print("Error:", error)
