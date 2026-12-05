# Day 18 - Regular Expression Special Patterns

import re

text = """
My name is James.
My phone number is 9876543210.
My email is james@gmail.com.
I am learning Python.
"""

# 1. Find digits
numbers = re.findall(r"\d+", text)
print("Numbers:", numbers)

# 2. Find words
words = re.findall(r"\w+", text)
print("Words:", words)

# 3. Find whitespace
spaces = re.findall(r"\s", text)
print("Whitespace count:", len(spaces))

# 4. Find phone number
phone = re.findall(r"\d{10}", text)
print("Phone number:", phone)

# 5. Find email address
email = re.findall(r"[\w.-]+@[\w.-]+\.\w+", text)
print("Email:", email)

# 6. Check whether text starts with My
result = re.search(r"^My", text)

if result:
    print("Text starts with My")
