# Day 28 - User Login System

import sqlite3
from contextlib import closing
from getpass import getpass
from importlib import import_module

from argon2.exceptions import InvalidHashError, VerificationError

# 1. Import registration module
registration = import_module("03_user_registration")


# 2. Create login function
def login_user(username, password):

    username = username.strip().casefold()

    # Connect to the existing database
    with closing(sqlite3.connect(registration.DB_PATH)) as db:

        # Retrieve stored password hash
        row = db.execute(
            "SELECT password_hash FROM users WHERE username = ?",
            (username,)
        ).fetchone()

    # Check whether the user exists
    if row is None:
        return False

    # 3. Verify password
    try:
        return registration.hasher.verify(row[0], password)

    except (VerificationError, InvalidHashError):
        return False


# 4. Run login system
if __name__ == "__main__":

    if not registration.DB_PATH.is_file():
        raise SystemExit("Run 03_user_registration.py first.")

    name = input("Username: ")
    password = getpass("Demo password: ")

    # 5. Display login result
    if login_user(name, password):
        print("Login successful!")
    else:
        print("Invalid username or password.")
