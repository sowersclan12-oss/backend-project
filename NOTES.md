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

- Protecting routes with decorators:

- Added wellbeing_tracker/auth.py with a reusable token_required decorator.
- The decorator:
  - Reads the Authorization header.
  - Requires the Bearer <token> format.
  - Rejects missing or malformed headers with HTTP 401.
  - Decodes JWTs using the configured JWT_SECRET.
  - Requires algorithms=["HS256"].
  - Rejects tampered or invalid tokens with HTTP 401.
  - Rejects expired tokens with HTTP 401.
  - Converts payload["sub"] to an integer.
  - Stores the authenticated identity in g.current_user_id.
  - Calls protected route logic only after validation succeeds.
- Protected /profile by applying @token_required.
- Left registration and login unprotected so users can obtain tokens.
- Confirmed the authentication blueprint is registered through create_app.
- Confirmed routes with flask routes.
- Confirmed database path:
  sqlite:////Users/sower/Documents/backend-project/instance/development.db

Evidence:
- GET /profile without a token → 401
- GET /profile with one changed token character → 401
- GET /profile with a fresh valid token → 200 and "ok"
- flask routes showed:
  user_account.login  POST  /user_account/login
  user_account.user_account  POST  /user_account
- Commit:
  10920ad Protect profile route with JWT decorator
- Branch:
  unit-2-user-model
- Working tree:
  clean

Environment:
- macOS
- Flask app discovery for the current terminal:
  export FLASK_APP='wellbeing_tracker:create_app("development")'
- After opening a new terminal, run that export again before using flask run or flask shell.


## Evidence
