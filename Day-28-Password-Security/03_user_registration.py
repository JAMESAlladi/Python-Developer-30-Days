# Day 28 - User Registration System

import sqlite3
from contextlib import closing
from getpass import getpass
from importlib import import_module
from pathlib import Path

from argon2 import PasswordHasher

# 1. Import previous password validation file
validator = import_module("02_password_validation")

# 2. Create password hasher
hasher = PasswordHasher()

# 3. Define database location
DB_PATH = Path(__file__).with_name("users.db")


# 4. User registration function
def register_user(username, password):

    username = username.strip().casefold()

    if not username:
        return "Enter a username."

    # Validate password
    result = validator.validate_password(password)

    if result != "Passed all checks.":
        return result

    # Hash password
    password_hash = hasher.hash(password)

    # Connect to SQLite database
    with closing(sqlite3.connect(DB_PATH)) as db:

        # Create users table
        db.execute("""
            CREATE TABLE IF NOT EXISTS users (
                username TEXT PRIMARY KEY,
                password_hash TEXT NOT NULL
            )
        """)

        # Insert new user
        cursor = db.execute("""
            INSERT INTO users (username, password_hash)
            VALUES (?, ?)
            ON CONFLICT(username) DO NOTHING
        """, (username, password_hash))

        db.commit()

        # Check duplicate username
        if cursor.rowcount == 0:
            return "Username already taken."

    return "Registration successful!"


# 5. Run registration system
if __name__ == "__main__":

    name = input("Username: ")
    password = getpass("Demo password: ")

    print(register_user(name, password))
