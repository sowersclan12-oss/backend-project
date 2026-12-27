# Project notes

## Current project

cd /Users/sower/Documents/backend-project
source .venv/bin/activate
flask run

- Route: POST /user_account
- Implementation path: wellbeing_tracker/blueprints.py
- Blueprint registration: wellbeing_tracker/__init__.py
- User model: wellbeing_tracker/models.py
- Database extension: wellbeing_tracker/extensions.py
- Database: instance/development.db

## Lesson contracts
- Registration behavior:
Malformed input — 400: invalid_registration; "Registration data is invalid."; create no user.
Username conflict — 409: username_unavailable; "That username cannot be used."; create no user.
Successful registration — 201: store only a generated password hash; return public fields such as id, username, and created_at.
Validation rules
* JSON body must be an object.
* Required fields: username and password.
* Both values must be strings.
* Username length: 1–150 characters.
* Password length: 8–128 characters.
Responses
* 400 Bad Request — malformed registration:{
*   "error": {
*     "code": "invalid_registration",
*     "message": "Registration data is invalid."
*   }
* }
* 409 Conflict — unavailable username:{
*   "error": {
*     "code": "username_unavailable",
*     "message": "That username cannot be used."
*   }
* }
* 201 Created — successful registration with only id, username, and created_at.

- Password verification behavior:

## Evidence
- Database audit:
- Correct-password result:
- Wrong-password result:
- Commit:

