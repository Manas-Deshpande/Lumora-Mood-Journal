# Lumora — Mood Journal

A very small full-stack learning project using:

- HTML
- Tailwind CSS
- JavaScript
- Python
- FastAPI

## Features

- Select a mood
- Add a short journal thought
- View recent entries
- Delete an entry
- REST API built with FastAPI
- Responsive aesthetic frontend

## Project structure

lumora_mood_journal/
├── frontend/
│   └── index.html
├── backend/
│   ├── main.py
│   └── requirements.txt
└── README.md

## Run the backend

Open Command Prompt inside the `backend` folder:

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
```

The API will run at:

http://127.0.0.1:8000

FastAPI's automatic API documentation:

http://127.0.0.1:8000/docs

## Run the frontend

Open `frontend/index.html` in your browser.

For a cleaner local development setup, you can also run:

```bash
cd frontend
python -m http.server 5500
```

Then open:

http://127.0.0.1:5500

## What you should learn from this project

Frontend:

HTML → Tailwind → JavaScript → fetch()

Backend:

FastAPI → routes → Pydantic → JSON → CRUD

The data is intentionally stored in Python memory so that the project stays simple. If the server restarts, entries are cleared.

## Next upgrade

After understanding this version, replace the in-memory list with SQLite/PostgreSQL and SQLAlchemy.
