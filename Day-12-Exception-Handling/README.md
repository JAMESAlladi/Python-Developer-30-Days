# Day 12 – Exception Handling in Python

## Overview
Exception handling allows Python programs to manage runtime errors without unexpectedly stopping program execution.

## Topics Covered

1. try and except
2. Multiple exception handling
3. else block
4. finally block
5. raise keyword
6. Real-world exception handling
7. Coding challenges

## Important Keywords

| Keyword | Description |
|---|---|
| try | Contains code that may generate an exception |
| except | Handles an exception |
| else | Executes when no exception occurs |
| finally | Executes whether an exception occurs or not |
| raise | Manually raises an exception |

## Example

```python
try:
    number = int(input("Enter a number: "))
    print("Number:", number)

except ValueError:
    print("Invalid input!")

finally:
    print("Program completed.")
```

## Real-World Application

Created a safe calculator that handles:
- Invalid numerical inputs
- Division by zero
- Invalid operators

## Coding Challenges

- Safe integer input
- Safe division
- List index handling

## Interview Questions

1. What is exception handling in Python?
2. What is the difference between an error and an exception?
3. What is the purpose of try and except?
4. What is the difference between else and finally?
5. What is the use of the raise keyword?
6. What is ZeroDivisionError?
7. What is ValueError?

## Learning Outcome

Learned how to handle runtime errors and build more reliable Python applications.

**Day 12 Status: Completed** 🚀
