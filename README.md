Setup: clone the GitHub repository, create/activate the virtual environment, install requirements.txt, state the command that runs the Flask app:
* source .venv/bin/activate
* export FLASK_APP='wellbeing_tracker:create_app("development")'
* flask run

Environment variables: .env.example has JWT_SECRET and DATABASE_URL variables with placeholders NOT the actual values. The real .env stays local and must not be committed. Added to .gitignore and never paste secret values.

Migrations: migrations now exist in the repository.

BE106 UNIT 4:
L2-Docker Compose with a database

Project: Wellbeing Tracker backend
Branch: unit-3-blueprint-review

Migrations: the project includes the existing migrations/ folder, the Compose command runs flask --app wellbeing_tracker db upgrade inside the web container.
Docker Compose: the clone-and-run flow:
Start Docker Desktop.
Create a private .env from .env.example.
Run docker compose up --build -d.
Check docker compose ps for a healthy db and running web.
Run the migration command.
Verify /health, registration, login, and creating a check-in.
Run docker compose down and docker compose up -d to verify data persists.
Warning: docker compose down -v deletes the database volume.
Keep .env private and never commit secrets.

* GET/PATCH /profile
* GET /profile/admin_status
* GET /health
* POST /user_account
curl -i -X POST http://127.0.0.1:8000/user_account \ 
* POST /user_account/login
curl -i -X POST http://127.0.0.1:8000/user_account/login \
* CRUD routes under /check_ins
curl -i -X GET http://127.0.0.1:8000/check_ins \
