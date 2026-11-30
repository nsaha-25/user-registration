"""Integration tests for the Flask form and validation functions."""

from app import app


def test_registration_page():
    client = app.test_client()
    response = client.get('/')

    assert response.status_code == 200
    assert b'User Registration' in response.data
    assert b'name="name"' in response.data
    assert b'name="password"' in response.data
    assert b'name="birthdate"' in response.data


def test_successful_registration():
    client = app.test_client()
    response = client.post('/', data={
        'name': 'Alex Smith',
        'password': 'Hello123',
        'birthdate': '2000-01-15'
    })

    assert response.status_code == 200
    assert b'Registration successful!' in response.data
    assert b'Hello123' not in response.data


def test_invalid_registration():
    client = app.test_client()
    response = client.post('/', data={
        'name': '',
        'password': 'Abc12',
        'birthdate': '2000-02-30'
    })

    assert response.status_code == 200
    assert b'Name is required.' in response.data
    assert b'Password must have at least 8 characters and one digit.' in response.data
    assert b'Enter a valid birthdate that is not in the future.' in response.data
    assert b'Registration successful!' not in response.data
