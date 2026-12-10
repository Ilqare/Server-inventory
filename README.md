# Server Inventory

A small project for managing a list of servers. It has our own CRUD API
(FastAPI + SQLite), a console application that uses this API, and a lookup
of an IP address through the public API https://ipwho.is.

## Features
- Create, list, update and delete servers (own CRUD API)
- Data is stored in a SQLite database (SQLAlchemy), so it survives restarts
- Validation: name 1-50 characters, role up to 50 characters, valid IPv4/IPv6 address
- Write operations (POST, PUT, DELETE) require an API key; reading is public
- IP lookup in the console app: country, city and ISP from ipwho.is
- Clear error messages when the API or the public service fails

## Project structure
```
app/main.py            API endpoints
app/models.py          Database table
app/database.py        Database connection
app/security.py        API key check
cli.py                 Console application
tests/                 Unit tests (pytest)
Dockerfile             Container image for the API
.github/workflows/     CI: tests, dependency audit, Docker check
docs/requirements.md   Requirements, user stories, acceptance criteria
docs/security-review.md  Security review (OWASP Top 10:2025)
```

## Setup
```
git clone https://github.com/Ilqare/Server-inventory.git
cd Server-inventory
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Run
Choose an API key (any secret text) and set it in both terminals.

Terminal 1 (API):
```
set API_KEY=my-secret-key
uvicorn app.main:app --reload
```
API docs: http://127.0.0.1:8000/docs

Terminal 2 (console app):
```
set API_KEY=my-secret-key
python cli.py
```
Without the key, create, update and delete return 401 (listing still works).

## Run with Docker
```
docker build -t server-inventory .
docker run -p 8000:8000 -e API_KEY=my-secret-key -v inventory-data:/data server-inventory
```
The database is stored in the /data volume, and the container runs as a
normal user, not root.

## API endpoints
| Method | Path | Description | Key needed | Success | Errors |
|--------|------|-------------|------------|---------|--------|
| POST | /servers | Create a server | yes | 201 | 401, 422 |
| GET | /servers | List all servers | no | 200 | |
| GET | /servers/{id} | Get one server | no | 200 | 404 |
| PUT | /servers/{id} | Update a server | yes | 200 | 401, 404, 422 |
| DELETE | /servers/{id} | Delete a server | yes | 204 | 401, 404 |

The key is sent in the `X-API-Key` header.

## Tests
```
pytest
```
13 tests cover the CRUD operations, invalid IP, empty name, name and role
length boundaries, missing server (404), and the API key rules (wrong key,
missing key, unconfigured server). Tests use a temporary in-memory database.

## Continuous integration
GitHub Actions runs on every push and pull request:
- `test`: runs pytest
- `audit`: checks dependencies for known vulnerabilities (pip-audit)
- `docker`: builds the image, starts the container, checks that a write
  without a key gets 401, creates a server with the key, and checks that the
  container does not run as root

## Documentation
- [Requirements and user stories](docs/requirements.md)
- [Security review](docs/security-review.md)

## Git workflow
Every change was made on its own branch and merged with a pull request:
- `feature/crud-api`: CRUD API and tests
- `feature/cli`: first version of the console app
- `refactor/cli-cleanup`: CLI refactoring with code review
- `docs/readme`: first README
- `feature/sqlite-database`: SQLite persistence
- `ci/github-actions`: automated tests
- `docker/containerize`: Dockerfile and Docker check
- `security/owasp-review`: API key, non-root container, dependency audit
- `docs/readme-update`: this README

## Known limitations
One shared API key, no user accounts, no HTTPS or rate limiting. A real
deployment would add these.