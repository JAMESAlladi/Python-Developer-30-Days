# Day 17 - JSON Practice Questions

import json

# Q1. Create a dictionary and convert it into JSON.
person = {
    "name": "James",
    "age": 24,
    "city": "Hyderabad"
}

json_string = json.dumps(person, indent=4)
print("Q1 - JSON String:")
print(json_string)

# Q2. Convert JSON into a Python dictionary.
student_json = '{"name": "John", "course": "Python"}'
student = json.loads(student_json)

print("\nQ2 - Student Name:", student["name"])

# Q3. Add a new field to the dictionary.
student["level"] = "Beginner"
print("\nQ3 - Updated Student:")
print(student)

# Q4. Check whether a JSON string is valid.
try:
    json.loads('{"name": "James"}')
    print("\nQ4 - Valid JSON")
except json.JSONDecodeError:
    print("\nQ4 - Invalid JSON")
