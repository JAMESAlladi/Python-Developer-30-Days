# Day 17 - JSON Coding Challenges

import json

# Challenge 1: Convert a dictionary into JSON
employee = {
    "name": "James",
    "department": "IT",
    "salary": 50000
}

json_data = json.dumps(employee, indent=4)
print("Employee JSON:")
print(json_data)

# Challenge 2: Convert JSON into a Python dictionary
data = '{"name": "John", "age": 25, "city": "Hyderabad"}'

python_data = json.loads(data)

print("\nEmployee Name:", python_data["name"])
print("Age:", python_data["age"])
print("City:", python_data["city"])

# Challenge 3: Update a dictionary and convert it to JSON
python_data["role"] = "Python Developer"

updated_json = json.dumps(python_data, indent=4)

print("\nUpdated JSON:")
print(updated_json)

# Challenge 4: Handle invalid JSON
invalid_json = '{"name": "James", "age": }'

try:
    result = json.loads(invalid_json)
    print(result)
except json.JSONDecodeError:
    print("\nError: Invalid JSON format")
