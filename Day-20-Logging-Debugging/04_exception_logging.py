# Day 20 - Exception Logging

import logging

# Configure logging
logging.basicConfig(
    level=logging.DEBUG,
    format="%(levelname)s - %(message)s"
)

# Example 1: Handling division by zero
try:
    result = 10 / 0

except ZeroDivisionError:
    logging.exception("Division by zero error occurred")


# Example 2: Handling invalid input
try:
    number = int("Python")

except ValueError:
    logging.exception("Invalid number conversion")


# Example 3: Handling missing dictionary key
try:
    student = {"name": "James"}
    print(student["age"])

except KeyError:
    logging.exception("Student information is missing")


# Example 4: Successful operation
try:
    result = 20 / 5
    logging.info("Division successful: %s", result)

except ZeroDivisionError:
    logging.exception("Unexpected division error")

print("Exception logging practice completed!")
