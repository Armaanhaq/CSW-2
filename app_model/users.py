"""Small account helpers. Passwords are stored as salted bcrypt hashes."""

"""Account helpers using Python's built-in PBKDF2 password hashing."""

import sqlite3
import hashlib
import secrets
import hmac
import base64

ITERATIONS = 600_000


def hash_password(password):
    salt = secrets.token_bytes(16)

    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt,
        ITERATIONS
    )

    salt_text = base64.b64encode(salt).decode("utf-8")
    hash_text = base64.b64encode(password_hash).decode("utf-8")

    return f"pbkdf2_sha256${ITERATIONS}${salt_text}${hash_text}"


def verify_password(password, stored_hash):
    try:
        algorithm, iterations, salt_text, hash_text = stored_hash.split("$")

        if algorithm != "pbkdf2_sha256":
            return False

        salt = base64.b64decode(salt_text)
        expected_hash = base64.b64decode(hash_text)

        actual_hash = hashlib.pbkdf2_hmac(
            "sha256",
            password.encode("utf-8"),
            salt,
            int(iterations)
        )

        return hmac.compare_digest(actual_hash, expected_hash)

    except (ValueError, TypeError):
        return False


def register_user(conn, username, password):
    username = username.strip()

    if not username:
        return False, "Please enter a username."

    if len(password) < 8:
        return False, "Use a password with at least 8 characters."

    password_hash = hash_password(password)

    try:
        conn.execute(
            "INSERT INTO users (username, password_hash) VALUES (?, ?)",
            (username, password_hash)
        )
        conn.commit()
        return True, "Account created. You can now log in."

    except sqlite3.IntegrityError:
        return False, "That username is already registered."


def login_user(conn, username, password):
    row = conn.execute(
        "SELECT username, password_hash FROM users WHERE username = ?",
        (username.strip(),)
    ).fetchone()

    if row and verify_password(password, row[1]):
        return True, row[0]

    return False, "Incorrect username or password."
