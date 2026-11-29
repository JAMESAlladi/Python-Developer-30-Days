# Day 10 - Python File Modes

# Write mode (w)
with open("write_demo.txt", "w") as file:
    file.write("This is write mode.\n")

# Append mode (a)
with open("write_demo.txt", "a") as file:
    file.write("This is append mode.\n")

# Read mode (r)
with open("write_demo.txt", "r") as file:
    print(file.read())

# Reading all lines
with open("write_demo.txt", "r") as file:
    print(file.readlines())

# Using read() to read characters
with open("write_demo.txt", "r") as file:
    print(file.read(5))
