# Day 28 - Password Validation

MIN_LENGTH = 15

BLOCKED_PASSWORDS = {
    "password123456789",
    "123456789012345"
}


# 1. Create password validation function
def validate_password(password):

    # Check for empty passwords
    if not password.strip():
        return "Password cannot be blank."

    # Check minimum length
    if len(password) < MIN_LENGTH:
        return f"Use at least {MIN_LENGTH} characters."

    # Check blocked passwords
    if password.casefold() in BLOCKED_PASSWORDS:
        return "Choose a less common password."

    return "Passed all checks."


# 2. Test password validation
if __name__ == "__main__":

    print("Blank:", validate_password("   "))

    print("Short:", validate_password("hello"))

    print("Blocked:", validate_password(
        "Password123456789"
    ))

    print("Passphrase:", validate_password(
        "silver clouds over hills"
    ))
