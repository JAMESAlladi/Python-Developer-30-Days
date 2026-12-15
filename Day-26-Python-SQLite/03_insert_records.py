# Day 26 - Inserting Records into SQLite

import sqlite3

# Connect to the database
connection = sqlite3.connect("students.db")
cursor = connection.cursor()

# Insert a single record
cursor.execute("""
INSERT INTO students (name, age, course)
VALUES (?, ?, ?)
""", ("James", 24, "Python"))

# Insert multiple records
students = [
    ("John", 23, "Data Science"),
    ("David", 25, "Full Stack"),
    ("Emma", 22, "Artificial Intelligence")
]

cursor.executemany("""
INSERT INTO students (name, age, course)
VALUES (?, ?, ?)
""", students)

# Save changes
connection.commit()

print("Student records inserted successfully!")

# Close the connection
connection.close()
