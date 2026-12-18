# Day 28 – Password Security and User Authentication

## Overview

Day 28 of my 30-Day Python Developer Challenge focuses on
password security, user registration, authentication and
automated testing using Python, SQLite and Argon2.

This project demonstrates how to validate passwords,
store password hashes, authenticate users and test
authentication functionality.

## Learning Objectives

- Understand authentication and authorization.
- Implement password hashing using Argon2.
- Validate passwords using Python functions.
- Create a user registration system.
- Develop a user login system.
- Store user information in SQLite.
- Prevent duplicate registrations.
- Handle authentication exceptions.
- Perform automated testing using unittest.

## Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Programming language |
| SQLite | Database management |
| Argon2 | Password hashing |
| unittest | Automated testing |
| getpass | Hidden password input |
| pathlib | File path management |
| tempfile | Temporary test databases |
| importlib | Module importing |
| contextlib | Resource management |

## Project Structure

| File | Description |
|------|-------------|
| 01_password_hashing.py | Password hashing and verification |
| 02_password_validation.py | Password validation rules |
| 03_user_registration.py | User registration system |
| 04_user_login.py | User authentication system |
| 05_authentication_challenges.py | Automated authentication tests |
| requirements.txt | External dependencies |
| README.md | Project documentation |

## 1. Authentication

Authentication is the process of verifying the identity
of a user before granting access to an application.

Common authentication methods include:

- Username and password
- One-time passwords
- Biometric authentication
- Multi-factor authentication
- Token-based authentication

## 2. Authentication vs Authorization

| Authentication | Authorization |
|----------------|---------------|
| Verifies identity | Determines permissions |
| Checks user credentials | Checks access rights |
| Answers who you are | Answers what you can access |
| Example: User login | Example: Admin permissions |

This project implements password-based authentication.
Role-based authorization is a future enhancement.

## 3. Password Hashing

Password hashing converts a password into a one-way
representation that can be stored for later verification.

This project uses the Argon2 password hashing algorithm.

### Example

```python
from argon2 import PasswordHasher

hasher = PasswordHasher()

password = "demo-password-only"

hashed_password = hasher.hash(password)

print("Password hashed successfully!")
```

### Benefits

- Avoids storing plaintext passwords.
- Uses randomly generated salts.
- Makes password guessing more computationally expensive.
- Supports password verification.

## 4. Password Salting

A salt is a randomly generated value used during
password hashing.

Salting helps ensure that two users with identical
passwords receive different stored hashes.

Argon2 automatically generates a random salt when
using PasswordHasher with its default settings.

## 5. Password Validation

Password validation checks whether a password satisfies
the application's requirements.

### Implemented Rules

- Minimum password length of 15 characters.
- Reject empty passwords.
- Reject whitespace-only passwords.
- Reject passwords in a small demonstration blocklist.

### Example

```python
def validate_length(password):
    if len(password) < 15:
        return "Password is too short."

    return "Password length accepted."
```

## 6. User Registration System

The registration system allows new users to create
an account using a username and password.

### Registration Workflow

1. Accept the username.
2. Normalize the username.
3. Validate the password.
4. Generate an Argon2 password hash.
5. Connect to the SQLite database.
6. Insert the username and password hash.
7. Check for duplicate usernames.
8. Return the registration result.

### Expected Output

```text
Username: James
Demo password:
Registration successful!
```

### Duplicate Registration

```text
Username already taken.
```

## 7. Database Management

SQLite stores registered user information locally.

### Database Name

```text
users.db
```

### Database Schema

```sql
CREATE TABLE IF NOT EXISTS users (
    username TEXT PRIMARY KEY,
    password_hash TEXT NOT NULL
);
```

### Table Description

| Column | Data Type | Purpose |
|--------|-----------|---------|
| username | TEXT | Unique username |
| password_hash | TEXT | Encoded Argon2 password hash |

### Database Operations

| SQL Command | Purpose |
|-------------|---------|
| CREATE TABLE | Create the users table |
| INSERT | Register new users |
| SELECT | Retrieve user information |
| ON CONFLICT | Handle duplicate usernames |

## 8. User Login System

The login system verifies credentials using the
stored password hash.

### Login Workflow

1. Accept username and password.
2. Normalize the username.
3. Retrieve the stored password hash.
4. Verify the entered password using Argon2.
5. Return the authentication result.

### Successful Login

```text
Username: James
Demo password:
Login successful!
```

### Failed Login

```text
Invalid username or password.
```

## 9. Authentication Workflow Diagram

```mermaid
flowchart TD
    A[Enter credentials] --> B[Normalize username]
    B --> C[Search SQLite database]
    C --> D{User exists?}
    D -->|Yes| E[Verify password with Argon2]
    D -->|No| F[Login failed]
    E --> G{Password matches?}
    G -->|Yes| H[Login successful]
    G -->|No| F
```

## 10. Exception Handling

Exception handling helps the application respond to
invalid credentials and unexpected hash formats.

| Exception | Purpose |
|-----------|---------|
| VerifyMismatchError | Handle incorrect passwords |
| VerificationError | Handle verification failures |
| InvalidHashError | Handle invalid password hashes |

## 11. Automated Testing

Python's unittest framework verifies authentication
functionality through five test cases.

| Test Case | Expected Result |
|-----------|-----------------|
| Correct password | Login successful |
| Incorrect password | Login rejected |
| Unknown username | Login rejected |
| Short password | Registration rejected |
| Duplicate username | Registration rejected |

### Testing Features

- Temporary SQLite databases.
- Independent test environments.
- Automatic test cleanup.
- Username normalization checks.
- Protection of existing user records during testing.

## 12. Installation

### Clone the Repository

```bash
git clone https://github.com/JAMESAlladi/Python-Developer-30-Days.git
```

### Navigate to the Project

```bash
cd Python-Developer-30-Days/Day-28-Password-Security
```

### Create a Virtual Environment

```bash
python3 -m venv venv
```

### Activate the Virtual Environment

macOS and Linux

```bash
source venv/bin/activate
```

Windows PowerShell

```powershell
.\venv\Scripts\Activate.ps1
```

### Install Dependencies

```bash
python -m pip install -r requirements.txt
```

## 13. How to Run the Project

### Password Hashing

```bash
python 01_password_hashing.py
```

### Password Validation

```bash
python 02_password_validation.py
```

### User Registration

```bash
python 03_user_registration.py
```

### User Login

```bash
python 04_user_login.py
```

### Authentication Tests

```bash
python 05_authentication_challenges.py
```

Expected test summary when all tests pass:

```text
Ran 5 tests

OK
```

## 14. Security Practices Implemented

- Argon2 password hashing.
- Random password salts.
- Parameterized SQL queries.
- Hidden password input.
- Password length validation.
- Duplicate username prevention.
- Generic login failure messages.
- Temporary databases for automated tests.

## 15. Real-World Applications

Authentication systems are commonly used in:

- E-commerce applications
- Student management systems
- Social media platforms
- Employee management systems
- Online learning platforms
- Web applications
- Mobile applications

## 16. Future Improvements

- JWT authentication.
- FastAPI authentication endpoints.
- Role-based access control.
- Multi-factor authentication.
- Password reset functionality.
- Login rate limiting.
- Email verification.
- Expanded password blocklist.
- Authentication activity logging.
- PostgreSQL database integration.

## 17. What I Learned

- Understanding password security.
- Implementing password hashing and verification.
- Writing reusable Python functions.
- Connecting authentication systems to databases.
- Handling duplicate registrations.
- Working with Python modules.
- Implementing automated test cases.
- Understanding backend authentication workflows.

## 18. Project Limitations

This is an educational command-line authentication
project. It requires additional security controls,
testing and review before production deployment.

Use demonstration credentials only.
Keep users.db and virtual environment files out
of the GitHub repository.

## 19. Next Topic

Day 29 – REST API Testing with FastAPI and Pytest

## Author

James Alladi

GitHub: https://github.com/JAMESAlladi

## Learning Challenge

30 Days of Python Developer Learning
