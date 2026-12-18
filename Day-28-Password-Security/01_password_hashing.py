# Day 28 - Password Hashing Basics

from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError

# 1. Create password hasher
hasher = PasswordHasher()

# 2. Example password
password = "demo-password-only"

# 3. Generate password hash
hashed_password = hasher.hash(password)

print("Password hashed successfully!")

# 4. Verify password
def verify_password(stored_hash, entered_password):
    try:
        return hasher.verify(stored_hash, entered_password)
    except VerifyMismatchError:
        return False


# 5. Test correct password
print("Correct password:",
      verify_password(hashed_password, password))

# 6. Test incorrect password
print("Wrong password:",
      verify_password(hashed_password, "wrong-password"))
