Backend-project; wellbeing_tracker:

Live URL: https://backend-project-ourd.onrender.com
Health check/verify deployment: curl -i https://backend-project-ourd.onrender.com/health

Expected response:
HTTP/2 200
{"status":"ok"}

Repository:
GitHub: sowersclan12-oss/backend-project
Branch: unit-3-blueprint-review
Release tag: v1.0
Repository URL: https://github.com/sowersclan12-oss/backend-project

Stack:
Backend: Flask
Language: Python
Database: PostgreSQL
ORM/database layer: Flask-SQLAlchemy
Migrations: Flask-Migrate / Alembic
Authentication: JWT bearer tokens; .env holds all secrets and passwords
Containerization: Docker and Docker Compose
Deployment: Render

Deployment failure:
Neon database was initially missing application tables.
The failure was diagnosed from Render logs and fixed by running:
docker compose exec -e DATABASE_URL="$DATABASE_URL" web flask --app wellbeing_tracker db upgrade
The migration was run with DATABASE_URL temporarily pointing to Neon, then unset.

README check; stranger commands:
git clone https://github.com/sowersclan12-oss/backend-project.git
cd backend-project
Start Docker Desktop, then create a private environment file from the example:
cp .env.example .env

Edit .env and enter valid local values for JWT_SECRET and DATABASE_URL. Never commit or paste .env.

Start the services:
docker compose up --build -d
docker compose ps

Apply the existing migrations:
docker compose exec web flask --app wellbeing_tracker db upgrade

Verify the API:
curl -i http://127.0.0.1:8000/health

Then follow the README’s route checks:
curl -i -X POST http://127.0.0.1:8000/user_account \
  -H 'Content-Type: application/json' \
  --data '{"username":"TEST_USER","password":"TEST_PASSWORD"}'

curl -i -X POST http://127.0.0.1:8000/user_account/login \
  -H 'Content-Type: application/json' \
  --data '{"username":"TEST_USER","password":"TEST_PASSWORD"}'

Use the returned token only locally to test the authenticated check-in request. In any pasted evidence, replace passwords and tokens with ****.

Finally, verify restart persistence:
docker compose down
docker compose up -d
docker compose ps

curl -i http://127.0.0.1:8000/health

Do not use docker compose down -v, because -v deletes the database volume. 

