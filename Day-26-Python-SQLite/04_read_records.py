# Day 26 - Reading Records from SQLite

import sqlite3

# Connect to the database
connection = sqlite3.connect("students.db")
cursor = connection.cursor()

# 1. Retrieve all student records
cursor.execute("SELECT * FROM students")

students = cursor.fetchall()

print("All Student Records:")

for student in students:
    print(student)

# 2. Retrieve a specific student
cursor.execute(
    "SELECT * FROM students WHERE name = ?",
    ("James",)
)

student = cursor.fetchone()

print("\nSpecific Student:")
print(student)

# 3. Filter students by age
cursor.execute(
    "SELECT * FROM students WHERE age > ?",
    (23,)
)

print("\nStudents Older Than 23:")

for student in cursor.fetchall():
    print(student)

# 4. Count total students
cursor.execute("SELECT COUNT(*) FROM students")

total = cursor.fetchone()[0]

print("\nTotal Students:", total)

# Close the connection
connection.close()
