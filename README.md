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

Backend-project/wellbeing_tracker:
| Endpoint name         | Path         | Method         | Purpose         | Success status         | Error status + exact condition        | Visibility         |
Account: Register      | /user_account/register     | POST     | Register account | 201 | 400 Bad Request; 409 Conflict  | Private; Owner/Admin only   |
Account: Login     | /user_account/{id}/login     | POST     | User login  | 200  | 400 Bad Request; 401 Unauthorized; 409 Conflict  | Private; Owner/Admin only   | Profile: Create     | /user_profile     | POST     | User profile  | 201  | 400 Bad Request; 409 Conflict  | Private; Owner/Admin only   |
Profile: View     | /user_profile/{id}/view     | GET     | View user profile  | 200  | 400 Bad Request; 401 Unauthorized; 404 Not Found; 409 Conflict  | Private; Owner/Admin only   | Profile: Update     | /user_profile/[id}/update     | PUT     | Update user profile  | 200  | 400 Bad Request; 401 Unauthorized; 404 Not Found; 409 Conflict  | Private; Owner/Admin only   | Profile Delete     | /user_profile/{id}/delete     | DELETE     | Delete user profile  | 204  | 400 Bad Request; 401 Unauthorized; 404 Not Found; 409 Conflict  | Private; Owner/Admin only   |
Daily check-ins collection: Create     | /daily_collection     | POST     | Create check-in collection  | 201  | 400 Bad Request; 401 Unauthorized; 404 Not Found; 409 Conflict  | Private; Owner/Admin only   |
Daily check-ins collection: List      | /daily_collection/{id}/list     | GET     | List daily collection  | 200  | 400 Bad Request; 401 Unauthorized; 404 Not Found; 409 Conflict  | Private; Owner/Admin only   |
One daily check-in item: Create     | /one_daily     | POST     | Create one-daily  | 201  | 400 Bad Request; 401 Unauthorized; 404 Not Found; 409 Conflict  | Private  ; Owner/Admin only |
One daily check-in item: View     | /one_daily/{id}/view     | GET     | View one-daily  | 200  | 400 Bad Request; 401 Unauthorized; 404 Not Found; 409 Conflict  | Private; Owner/Admin only   |
One daily check-in item: Update     | /one_daily/{id}/update     | PUT     | Update one-daily  | 200  | 400 Bad Request; 401 Unauthorized; 404 Not Found; 409 Conflict  | Private; Owner/Admin only  |
One daily check-in item: Delete     | /one_daily/{id}/delete     | DELETE     | Delete one-daily  | 204  | 400 Bad Request; 401 Unauthorized; 404 Not Found; 409 Conflict  | Private; Owner/Admin only  |

Here’s the course-review command sheet, using your actual branch and live URL. Run commands from the terminal whose prompt shows backend-project, not the broken-deploy log terminal.
Git and GitHub

Bash
cd /Users/sower/Documents/backend-project
git branch --show-current
git status
git log -1 --oneline
git remote -v
git push --set-upstream origin unit-3-blueprint-review
Expected branch:

Text
unit-3-blueprint-review
If git status shows only untracked body.json or broken-deploy/, do not add them unless you intentionally want them tracked.
To inspect the files committed on the current branch:

Bash
git ls-tree -r --name-only HEAD
Docker Compose
From the project directory:

Bash
docker compose up --build -d
docker compose ps
docker compose exec web flask --app wellbeing_tracker db upgrade
curl -i http://127.0.0.1:8000/health
docker compose down
docker compose up -d
docker compose ps
curl -i http://127.0.0.1:8000/health
Do not run this unless you intend to delete the database volume:

Bash
docker compose down -v
To inspect logs:

Bash
docker compose logs web
docker compose logs db
Live deployment

Bash
curl -i https://backend-project-ourd.onrender.com/health
Then use the exact routes documented in your README:

Bash
curl -i -X POST https://backend-project-ourd.onrender.com/user_account \
  -H 'Content-Type: application/json' \
  --data '{"username":"NEW_TEST_USER","password":"YOUR_LOCAL_TEST_PASSWORD"}'

Bash
curl -i -X POST https://backend-project-ourd.onrender.com/user_account/login \
  -H 'Content-Type: application/json' \
  --data '{"username":"NEW_TEST_USER","password":"YOUR_LOCAL_TEST_PASSWORD"}'
For pasted evidence, replace the password and token with ****. Never paste a real secret or bearer token.
What to paste in the course review
* git branch --show-current and git status
* The GitHub page showing Public
* The README’s clone, .env, Compose startup, migration, and verification commands
* Redacted curl status lines and JSON bodies
* Only the relevant ownership and configuration excerpts
The one remaining checklist item is to verify that your GitHub README contains the exact migration command and exact stranger-run verification commands, not merely that Docker files exist. Open the README on GitHub and paste that specific section here.

For your project, the migration command documented in the README is:

Bash
docker compose exec web flask --app wellbeing_tracker db upgrade
Run it from the terminal in the project directory:

Bash
cd /Users/sower/Documents/backend-project
docker compose up --build -d
docker compose exec web flask --app wellbeing_tracker db upgrade
Then verify the containers and health endpoint:

Bash
docker compose ps
curl -i http://127.0.0.1:8000/health
For a stranger, the README should state this order clearly:

Bash
docker compose up --build -d
docker compose exec web flask --app wellbeing_tracker db upgrade
docker compose ps
curl -i http://127.0.0.1:8000/health
Do not use docker compose down -v; that deletes the database volume. Since your GitHub README currently says the migration command runs inside the web container, paste the exact README section from GitHub showing these commands so we can close the remaining documentation check.