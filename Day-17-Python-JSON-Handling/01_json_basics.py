# Day 17 - Python JSON Basics

import json

# 1. Python dictionary
student = {
    "name": "James",
    "age": 24,
    "role": "Python Developer",
    "skills": ["Python", "SQL", "HTML"]
}

# 2. Convert dictionary into JSON string
json_data = json.dumps(student, indent=4)
print("JSON Data:")
print(json_data)

# 3. Convert JSON string back into dictionary
python_data = json.loads(json_data)

print("\nPython Dictionary:")
print(python_data)

# 4. Access JSON values
print("\nStudent Name:", python_data["name"])
print("Student Role:", python_data["role"])
print("Student Skills:", python_data["skills"])
