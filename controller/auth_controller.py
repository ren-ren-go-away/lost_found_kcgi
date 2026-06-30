import random
from datetime import datetime, timedelta

from flask import session
from werkzeug.security import generate_password_hash, check_password_hash

from model.user_model import (
    create_user,
    get_user_by_email,
    get_user_by_id,
    verify_user,
    delete_user_by_id
)


def generate_otp():
    """Generates a random 6-digit OTP."""
    return str(random.randint(100000, 999999))


def send_verification_email(email, otp):
    """
    Temporary implementation.
    Later this will send an actual email.
    """

    print("--------------------------------")
    print(f"Verification email for: {email}")
    print(f"OTP: {otp}")
    print("--------------------------------")


def register(student_id, name, email, password):
    """
    Registers a new user.
    Returns (success, message)
    """

    existing_email = get_user_by_email(email)

    if existing_email:

        if existing_email["is_verified"]:
            return False, "Email already exists."

        expiry = datetime.fromisoformat(existing_email["verification_expires_at"])

        if expiry <= datetime.now():
            delete_user_by_id(existing_email["id"])
        else:
            return False, "Please verify your email first."

    otp = generate_otp()

    expiry = datetime.now() + timedelta(minutes=5)

    password_hash = generate_password_hash(password)

    create_user(
        student_id,
        name,
        email,
        password_hash,
        otp,
        expiry
    )

    send_verification_email(email, otp)

    return True, "Registration successful. Please verify your email."


def login(email, password):
    """
    Logs a user in.
    Returns (success, message)
    """

    user = get_user_by_email(email)

    if not user:
        return False, "Invalid email or password."

    if not user["is_verified"]:
        return False, "Please verify your email."

    if not check_password_hash(user["password_hash"], password):
        return False, "Invalid email or password."

    session["user_id"] = user["id"]

    return True, "Login successful."


def logout():
    """Logs the current user out."""

    session.clear()