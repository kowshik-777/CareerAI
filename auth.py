
import hashlib
import hmac
import secrets

from database import create_user, get_user


def hash_password(password, salt=None):

    if salt is None:
        salt = secrets.token_bytes(16)

    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        salt,
        600_000
    )

    return salt.hex() + ":" + password_hash.hex()


def verify_password(password, stored_hash):

    try:
        salt_hex, original_hash = stored_hash.split(":")
        salt = bytes.fromhex(salt_hex)

        new_hash = hashlib.pbkdf2_hmac(
            "sha256",
            password.encode(),
            salt,
            600_000
        ).hex()

        return hmac.compare_digest(new_hash, original_hash)

    except (ValueError, TypeError):
        return False


def register_user(name, email, password):

    if not name.strip() or not email.strip():
        return False, "Name and email are required."

    if len(password) < 8:
        return False, "Password must contain at least 8 characters."

    password_hash = hash_password(password)

    if create_user(name.strip(), email.strip(), password_hash):
        return True, "Registration successful!"

    return False, "Email already registered."


def login_user(email, password):

    user = get_user(email)

    if user and verify_password(password, user[3]):
        return {
            "id": user[0],
            "name": user[1],
            "email": user[2]
        }

    return None
