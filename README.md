# \# Server Inventory

# 

# A small console application for managing a list of servers. The app talks to

# our own CRUD API (FastAPI) and also uses a public API (ipwho.is) to show the

# location and provider of a server's IP address.

# 

# \## Features

# \- Create, list, update and delete servers (own CRUD API)

# \- Validation: name must be 1-50 characters, IP must be a valid IPv4/IPv6 address

# \- IP lookup: country, city and ISP from the public API https://ipwho.is

# \- Clear error messages when the API or the public service fails

# 

# \## Project structure

# ```

# app/main.py          FastAPI CRUD API

# cli.py               Console application

# tests/test\_api.py    Unit tests (pytest)

# docs/requirements.md Requirements, user stories, acceptance criteria

# ```

# 

# \## Setup

# ```

# git clone https://github.com/Ilqare/Server-inventory.git

# cd Server-inventory

# python -m venv .venv

# .venv\\Scripts\\activate

# pip install -r requirements.txt

# ```

# 

# \## Run

# Terminal 1 (API):

# ```

# uvicorn app.main:app --reload

# ```

# API docs: http://127.0.0.1:8000/docs

# 

# Terminal 2 (console app):

# ```

# python cli.py

# ```

# 

# \## API endpoints

# | Method | Path | Description | Success | Errors |

# |--------|------|-------------|---------|--------|

# | POST | /servers | Create a server | 201 | 422 invalid data |

# | GET | /servers | List all servers | 200 | |

# | GET | /servers/{id} | Get one server | 200 | 404 not found |

# | PUT | /servers/{id} | Update a server | 200 | 404, 422 |

# | DELETE | /servers/{id} | Delete a server | 204 | 404 |

# 

# \## Tests

# ```

# pytest

# ```

# Tests cover the create endpoint, an invalid IP, an empty name, the name length

# boundary (50 vs 51 characters) and a missing server (404).

# 

# \## Requirements

# User stories and acceptance criteria are in

# \[docs/requirements.md](docs/requirements.md).

# 

# \## Git workflow

# \- `feature/crud-api`: CRUD API and tests (PR #1)

# \- `feature/cli`: first version of the console app (PR #2)

# \- `refactor/cli-cleanup`: CLI refactoring with code review (PR #3)

# \- `docs/readme`: this documentation

# 

# \## Note

# Data is stored in memory, so it resets when the API restarts. A database

# would be the next step.

