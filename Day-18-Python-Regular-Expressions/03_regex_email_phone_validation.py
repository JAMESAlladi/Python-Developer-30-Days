# Day 18 - Email and Phone Validation

import re

# 1. Email validation
def validate_email(email):
    pattern = r"^[\w.-]+@[\w.-]+\.[a-zA-Z]{2,}$"

    if re.match(pattern, email):
        return True
    return False


# 2. Phone number validation
def validate_phone(phone):
    pattern = r"^[6-9]\d{9}$"

    if re.match(pattern, phone):
        return True
    return False


# 3. Test email addresses
emails = [
    "james@gmail.com",
    "invalid-email",
    "john@yahoo.com"
]

for email in emails:
    print(email, ":", validate_email(email))


# 4. Test phone numbers
phone_numbers = [
    "9876543210",
    "1234567890",
    "8765432109"
]

for phone in phone_numbers:
    print(phone, ":", validate_phone(phone))
