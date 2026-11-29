"""FastAPI entry point.

Run from backend/:  uv run uvicorn app.main:app --reload
"app.main:app" means: import the module app/main.py, then use the variable `app` in it.
Same idea as FLASK_APP=app.main:app in Flask.
"""

from fastapi import FastAPI

app = FastAPI(title="Story Bank")


@app.get("/health")
def health() -> dict[str, str]:
    """Liveness check: returns ok if the API process is up."""
    return {"status": "ok"}
