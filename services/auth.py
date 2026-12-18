"""Hashing password (PBKDF2) dan proses login."""
import hashlib
import hmac
import os

from models.user import find_active_user

ITERATIONS = 600_000


def hash_password(password: str, salt: bytes | None = None,
                  iterations: int = ITERATIONS) -> str:
    salt = salt or os.urandom(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, iterations)
    return f"pbkdf2_sha256${iterations}${salt.hex()}${digest.hex()}"


def verify_password(password: str, stored: str) -> bool:
    try:
        _, iterations, salt, _ = stored.split("$")
        new_hash = hash_password(password, bytes.fromhex(salt), int(iterations))
    except ValueError:
        return False
    return hmac.compare_digest(new_hash, stored)


def login(username: str, password: str) -> dict | None:
    """Kembalikan data user jika cocok, selain itu None."""
    user = find_active_user(username)
    if user and verify_password(password, user["password_hash"]):
        return user
    return None
