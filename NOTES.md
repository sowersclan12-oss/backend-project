# Project notes

## Current project

cd /Users/sower/Documents/backend-project
source .venv/bin/activate
flask run

* Route: POST /user_account
* Implementation path: wellbeing_tracker/blueprints.py
* Blueprint registration: wellbeing_tracker/__init__.py
* User model: wellbeing_tracker/models.py
* Database extension: wellbeing_tracker/extensions.py
* Database: instance/development.db

## Lesson contracts
- Registration behavior:
* Malformed input — 400: invalid_registration; "Registration data is invalid."; create no user.
* Username conflict — 409: username_unavailable; "That username cannot be used."; create no user.
* Successful registration — 201: store only a generated password hash; return public fields such as id, username, and created_at.

- Validation rules:
* JSON body must be an object.
* Required fields: username and password.
* Both values must be strings.
* Username length: 1–150 characters.
* Password length: 8–128 characters.

- Registration hashing:
* File: wellbeing_tracker/blueprints.py
* Registration uses generate_password_hash(data["password"]).
* The original password is not stored or returned.
* Database: instance/development.db
* Table: users
* Verified row: kevin_test_001
* Stored value begins with scrypt:.

- Password verification behavior:
* File: wellbeing_tracker/models.py
* Added User.check_password(candidate_password).
* It uses check_password_hash(self.password_hash, candidate_password).
* Correct password result: True
* Incorrect password result: False

- Login and JWT issuance:

## Evidence
