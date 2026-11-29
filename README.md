# Story Bank

A personal app for storing STAR interview stories and filtering them by tag.

## Prerequisites
- Node 26 (`nvm use` reads `.nvmrc`)
- Python 3.14 + [uv](https://docs.astral.sh/uv/) (`backend/.python-version`)

## Run locally

Backend (http://localhost:8000, API docs at `/docs`):
```bash
cd backend
uv sync
uv run uvicorn app.main:app --reload
```

Frontend (http://localhost:3000):
```bash
cd frontend
npm install
npm run dev
```

> Note: tables are created with `create_all()` (no migrations yet). If you change a model,
> delete the local `.db` file and restart the backend.

## Architecture
<!-- TODO(Danny): one paragraph, written by you. -->
