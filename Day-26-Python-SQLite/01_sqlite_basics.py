# Day 26 - Python SQLite Database Basics

import sqlite3

# Create a database connection
connection = sqlite3.connect("students.db")

# Create a cursor object
cursor = connection.cursor()

# Check SQLite version
cursor.execute("SELECT sqlite_version()")

version = cursor.fetchone()

print("SQLite Version:", version[0])
print("Database connected successfully!")

# Close the connection
connection.close()

print("Database connection closed.")
