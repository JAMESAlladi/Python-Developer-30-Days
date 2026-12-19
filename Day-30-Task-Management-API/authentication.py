"""Day 30 account registration and HTTP Basic authentication for local practice."""
import re
from secrets import token_urlsafe

from argon2 import PasswordHasher
from argon2.exceptions import InvalidHashError, VerificationError
from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import HTTPBasic, HTTPBasicCredentials
from pydantic import BaseModel, SecretStr

import database

router = APIRouter()
security = HTTPBasic()
hasher = PasswordHasher()

# An unknown username still goes through the password check.
dummy_hash = hasher.hash(token_urlsafe(32))


class Registration(BaseModel):
    username: str
    password: SecretStr


@router.post("/register", status_code=201)
def register(account: Registration):
    username = account.username.strip().lower()
    password = account.password.get_secret_value()

    if not re.fullmatch(r"[a-z0-9_.-]{3,32}", username):
        raise HTTPException(422, "Use 3-32 letters A-Z, digits, dots, hyphens or underscores.")

    # This demo accepts printable ASCII for compatibility with HTTP Basic.
    if not (15 <= len(password) <= 128 and password.isascii()
            and password.isprintable() and password.strip()):
        raise HTTPException(422, "Use 15-128 printable ASCII characters, not only spaces.")

    if not database.create_user(username, hasher.hash(password)):
        raise HTTPException(409, "Username already taken")

    return {"username": username}


def current_user_id(credentials: HTTPBasicCredentials = Depends(security)) -> int:
    """Verify the password and return the account ID for protected endpoints."""
    username = credentials.username.strip().lower()
    user = database.find_user(username)
    stored_hash = user["password_hash"] if user else dummy_hash

    try:
        valid = hasher.verify(stored_hash, credentials.password)
    except (VerificationError, InvalidHashError):
        valid = False

    if not valid or user is None:
        raise HTTPException(
            status_code=401,
            detail="Invalid username or password",
            headers={"WWW-Authenticate": "Basic"},
        )

    return user["id"]
