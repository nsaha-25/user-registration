"""Unit tests for the three registration fields."""

from datetime import date, timedelta
from validation import validate_name, validate_password, validate_birthdate


def test_valid_name():
    assert validate_name('Alex Smith') == True


def test_empty_name():
    assert validate_name('') == False


def test_spaces_only_name():
    assert validate_name('   ') == False


def test_valid_password():
    assert validate_password('Hello123') == True


def test_short_password():
    assert validate_password('Abc12') == False


def test_password_without_digit():
    assert validate_password('HelloWorld') == False


def test_password_boundary():
    # Seven characters must be rejected.
    assert validate_password('Hello12') == False


def test_valid_birthdate():
    assert validate_birthdate('2000-01-15') == True


def test_invalid_birthdate():
    assert validate_birthdate('2000-02-30') == False


def test_future_birthdate():
    tomorrow = date.today() + timedelta(days=1)
    assert validate_birthdate(tomorrow.isoformat()) == False


def test_empty_birthdate():
    assert validate_birthdate('') == False
