# Mini Task Tracker

A task-management application using FastAPI, Streamlit, SQLite and pytest.

## Features
- Create, list and update tasks.
- Streamlit interface for viewing, creating and editing.
- SQLite database persistence.
- Pydantic input validation.
- Status and priority filters.
- Creation and update timestamps.
- Four automated API tests.

## Project files
- `main.py` — FastAPI routes (the API/backend).
- `schemas.py` — input and output validation models.
- `database.py` — SQLite connection and table setup.
- `streamlit_app.py` — browser-based user interface.
- `tests/test_main.py` — automated tests.

The database is created automatically at `data/tasks.db`.

## Installation

Create and activate a virtual environment:

Windows:
```bash
python -m venv .venv
.venv\\Scripts\\activate
```

macOS/Linux:
```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install packages:
```bash
pip install -r requirements.txt
```

## Run the app

Use two terminals in the project folder. Activate the environment in both.

Terminal 1 — API:
```bash
uvicorn main:app --reload
```
API address: `http://127.0.0.1:8000`

Interactive API documentation: `http://127.0.0.1:8000/docs`

Terminal 2 — Streamlit UI:
```bash
streamlit run streamlit_app.py
```

## API endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/tasks` | Create a task |
| GET | `/tasks` | List tasks |
| GET | `/tasks?status=open` | Filter by status |
| GET | `/tasks?priority=high` | Filter by priority |
| PATCH | `/tasks/1` | Update task 1 |

Allowed priorities: `low`, `medium`, `high`.
Allowed statuses: `open`, `in_progress`, `done`.
Title length: 3–100 characters. Description: maximum 500 characters.

Example JSON for creating a task:
```json
{
  "title": "Prepare presentation",
  "description": "Finish the slides for class",
  "priority": "high"
}
```

## Run tests
```bash
pytest -v
```
Tests cover creation, listing, updating and invalid short titles. They use a temporary test database, not your real task database.

## Short demo
1. Start the API and Streamlit using the commands above.
2. In the Streamlit page, create `Prepare class assignment` with high priority.
3. Confirm it appears in the task list.
4. Open it, change status to `in_progress`, and save.
5. Refresh and confirm the change remains saved.
6. Change status to `done`.
7. Open `/docs` to show the API, then run `pytest -v` to show the tests.

## Push to GitHub
Create an empty repository on GitHub, then run these commands in this folder:
```bash
git init
git status
git add .
git commit -m "Build FastAPI and Streamlit task tracker"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
git push -u origin main
```
Replace the example GitHub URL with your own repository URL.
