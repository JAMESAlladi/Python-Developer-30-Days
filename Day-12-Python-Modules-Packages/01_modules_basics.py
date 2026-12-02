# Day 12 - Python Modules Basics

# 1. Creating reusable variables
student_name = "James"
student_age = 24

print("Student Name:", student_name)
print("Student Age:", student_age)


# 2. Creating reusable functions
def greet(name):
    return f"Hello, {name}!"


def add_numbers(a, b):
    return a + b


def multiply_numbers(a, b):
    return a * b


# 3. Calling functions
print(greet(student_name))

result = add_numbers(10, 20)
print("Addition:", result)

result = multiply_numbers(5, 4)
print("Multiplication:", result)


# 4. Understanding the module name
print("Module name:", __name__)


# 5. Main program condition
if __name__ == "__main__":
    print("This file is running directly.")
