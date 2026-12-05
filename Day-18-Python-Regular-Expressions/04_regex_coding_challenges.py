# Day 18 - Regular Expression Coding Challenges

import re

# Challenge 1: Extract all numbers from a sentence
text = "I have 2 laptops, 3 phones and 10 books."

numbers = re.findall(r"\d+", text)
print("Numbers:", numbers)


# Challenge 2: Extract all email addresses
text = "Contact us at james@gmail.com or john@yahoo.com"

emails = re.findall(r"[\w.-]+@[\w.-]+\.\w+", text)
print("Emails:", emails)


# Challenge 3: Replace multiple spaces with one space
text = "Python    is     easy    to learn."

cleaned_text = re.sub(r"\s+", " ", text)
print("Cleaned text:", cleaned_text)


# Challenge 4: Check whether a word starts with Python
word = "PythonDeveloper"

if re.match(r"^Python", word):
    print("The word starts with Python")
else:
    print("The word does not start with Python")


# Challenge 5: Extract words beginning with P
text = "Python Programming is Powerful"

words = re.findall(r"\bP\w*", text)
print("Words beginning with P:", words)
