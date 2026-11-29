# Day 10 - File Handling Coding Challenges

# Challenge 1: Write text into a file
with open("notes.txt", "w") as file:
    file.write("Python is powerful.\n")
    file.write("File handling is useful.\n")


# Challenge 2: Read a file
with open("notes.txt", "r") as file:
    content = file.read()

print("File content:")
print(content)


# Challenge 3: Count words in a file
words = content.split()
print("Word count:", len(words))


# Challenge 4: Count characters
print("Character count:", len(content))


# Challenge 5: Append a new line
with open("notes.txt", "a") as file:
    file.write("I am practicing Python every day.\n")

print("New line added successfully.")


# Challenge 6: Count lines
with open("notes.txt", "r") as file:
    lines = file.readlines()

print("Line count:", len(lines))
