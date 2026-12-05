# Day 18 - Python Regular Expression Basics

import re

text = "Python is easy to learn. Python is powerful."

# 1. Search for a word
result = re.search("Python", text)

if result:
    print("Word found:", result.group())
else:
    print("Word not found")

# 2. Find all occurrences
matches = re.findall("Python", text)
print("All matches:", matches)

# 3. Match at the beginning
result = re.match("Python", text)

if result:
    print("Starts with:", result.group())

# 4. Replace a word
updated_text = re.sub("Python", "Java", text)
print("Updated text:", updated_text)

# 5. Split text using spaces
words = re.split(" ", text)
print("Words:", words)
