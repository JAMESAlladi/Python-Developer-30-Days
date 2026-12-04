# Day 17 - JSON File Handling

import json

student = {
    "name": "James",
    "age": 24,
    "role": "Python Developer",
    "skills": ["Python", "SQL", "HTML"]
}

# 1. Write data into a JSON file
with open("student.json", "w") as file:
    json.dump(student, file, indent=4)

print("JSON file created successfully!")

# 2. Read data from the JSON file
with open("student.json", "r") as file:
    loaded_data = json.load(file)

print("\nStudent Details:")
print(loaded_data)

# 3. Access individual values
print("\nName:", loaded_data["name"])
print("Age:", loaded_data["age"])
print("Role:", loaded_data["role"])
