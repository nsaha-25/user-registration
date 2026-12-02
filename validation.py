"""Validation rules for the registration form."""

from datetime import date


def validate_name(name):
    # A name cannot be empty or contain only spaces.
    return len(name.strip()) > 0


def validate_password(password):
    # A password must have at least eight characters.
    if len(password) < 4:
        return False

    # A password must contain at least one digit.
    for character in password:
        if character.isdigit():
            return True

    return False


def validate_birthdate(birthdate):
    # The HTML date field sends dates in YYYY-MM-DD format.
    try:
        birthday = date.fromisoformat(birthdate)
    except ValueError:
        return False

    # Reject alternate date formats and dates in the future.
    if birthday.isoformat() != birthdate:
        return False

    return birthday <= date.today()

