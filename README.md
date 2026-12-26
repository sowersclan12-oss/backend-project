Setup: clone the GitHub repository, create/activate the virtual environment, install requirements.txt, state the command that runs the Flask app:
* source .venv/bin/activate
* export FLASK_APP='wellbeing_tracker:create_app("development")'
* flask run

Environment variables: .env.example has JWT_SECRET and DATABASE_URL variables with placeholders NOT the actual values. The real .env stays local and must not be committed. Added to .gitignore and never paste secret values.

Migrations: No migrations exist yet.