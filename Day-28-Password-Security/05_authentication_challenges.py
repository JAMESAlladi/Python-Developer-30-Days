# Day 28 - Authentication Coding Challenges

import unittest
from importlib import import_module
from pathlib import Path
from tempfile import TemporaryDirectory

# Import previous modules
registration = import_module("03_user_registration")
login = import_module("04_user_login")

DEMO_PASSWORD = "silver clouds over hills"


class AuthenticationTests(unittest.TestCase):

    # Create a temporary database for each test
    def setUp(self):
        folder = TemporaryDirectory()

        self.addCleanup(folder.cleanup)

        self.addCleanup(
            setattr,
            registration,
            "DB_PATH",
            registration.DB_PATH
        )

        registration.DB_PATH = Path(folder.name) / "test.db"

        result = registration.register_user(
            "James", DEMO_PASSWORD
        )

        self.assertEqual(
            result,
            "Registration successful!"
        )

    # Challenge 1 - Correct login
    def test_correct_login(self):
        self.assertTrue(
            login.login_user(" JAMES ", DEMO_PASSWORD)
        )

    # Challenge 2 - Incorrect password
    def test_wrong_password(self):
        self.assertFalse(
            login.login_user("James", "wrong-password")
        )

    # Challenge 3 - Unknown user
    def test_unknown_user(self):
        self.assertFalse(
            login.login_user("Alex", DEMO_PASSWORD)
        )

    # Challenge 4 - Short password
    def test_short_password(self):
        result = registration.register_user(
            "Alex", "short"
        )

        self.assertEqual(
            result,
            "Use at least 15 characters."
        )

    # Challenge 5 - Duplicate username
    def test_duplicate_username(self):
        result = registration.register_user(
            "james", "another demo password"
        )

        self.assertEqual(
            result,
            "Username already taken."
        )

        self.assertTrue(
            login.login_user("James", DEMO_PASSWORD)
        )


# Run all authentication tests
if __name__ == "__main__":
    unittest.main(verbosity=2)
