# Day 26 - Creating a SQLite Table

import sqlite3

# Connect to the database
connection = sqlite3.connect("students.db")

cursor = connection.cursor()

# Create students table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER,
    course TEXT
)
""")

# Save changes
connection.commit()

print("Students table created successfully!")

# Close the connection
connection.close()
