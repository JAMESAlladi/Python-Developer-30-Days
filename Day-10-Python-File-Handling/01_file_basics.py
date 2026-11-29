# Day 10 - Python File Handling Basics

# 1. Writing data to a file
with open("sample.txt", "w") as file:
    file.write("Hello, Python!\n")
    file.write("Learning file handling on Day 10.\n")

print("File written successfully.")


# 2. Reading data from a file
with open("sample.txt", "r") as file:
    content = file.read()

print("\nFile content:")
print(content)


# 3. Appending data to a file
with open("sample.txt", "a") as file:
    file.write("This line was added later.\n")

print("New content appended.")


# 4. Reading line by line
with open("sample.txt", "r") as file:
    for line in file:
        print(line.strip())


# 5. Counting lines in a file
with open("sample.txt", "r") as file:
    lines = file.readlines()

print("Total lines:", len(lines))
