# Day 26 - Updating and Deleting SQLite Records

import sqlite3

# Connect to the database
connection = sqlite3.connect("students.db")
cursor = connection.cursor()

# 1. Update a student's course
cursor.execute("""
UPDATE students
SET course = ?
WHERE name = ?
""", ("Python Developer", "James"))

print("Student course updated successfully!")

# 2. Update a student's age
cursor.execute("""
UPDATE students
SET age = ?
WHERE name = ?
""", (24, "John"))

print("Student age updated successfully!")

# 3. Delete a student record
cursor.execute("""
DELETE FROM students
WHERE name = ?
""", ("David",))

print("Delete operation completed!")

# 4. Save changes
connection.commit()

# 5. Display remaining records
cursor.execute("SELECT * FROM students ORDER BY id")

print("\nUpdated Student Records:")

for student in cursor.fetchall():
    print(student)

# Close the connection
connection.close()
