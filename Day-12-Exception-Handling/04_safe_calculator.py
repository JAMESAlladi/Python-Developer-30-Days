# Day 12 - Safe Calculator

try:
    num1 = float(input("Enter first number: "))
    operator = input("Enter operator (+, -, *, /): ")
    num2 = float(input("Enter second number: "))

    if operator == "+":
        result = num1 + num2

    elif operator == "-":
        result = num1 - num2

    elif operator == "*":
        result = num1 * num2

    elif operator == "/":
        result = num1 / num2

    else:
        raise ValueError("Invalid operator!")

    print("Result:", result)

except ValueError as error:
    print("Input Error:", error)

except ZeroDivisionError:
    print("Error: Cannot divide by zero.")

finally:
    print("Calculator program finished.")
