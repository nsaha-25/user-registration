"""A simples Flask registration form """

from flask import Flask, render_template, request
from validation import validate_name, validate_password, validate_birthdate

app = Flask(__name__)


@app.route('/', methods=['GET', 'POST'])
def registration():
    errors = []
    success = False
    name = ''
    birthdate = ''

    if request.method == 'POST':
        # Read the values submitted by the registration form.
        name = request.form.get('name', '')
        password = request.form.get('password', '')
        birthdate = request.form.get('birthdate', '')

        # Validate each field on the server.
        if not validate_name(name):
            errors.append('Name is required.')

        if not validate_password(password):
            errors.append('Password must have at least 8 characters and one digit.')

        if not validate_birthdate(birthdate):
            errors.append('Enter a valid birthdate that is not in the future.')

        if len(errors) == 0:
            success = True
            name = ''
            birthdate = ''

    # Never send the submitted password back to the browser.
    return render_template('registration.html', errors=errors,
                           success=success, name=name, birthdate=birthdate)


if __name__ == '__main__':
    app.run()
