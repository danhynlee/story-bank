"""FastAPI entry point.

Run from backend/:  uv run uvicorn app.main:app --reload
"app.main:app" means: import the module app/main.py, then use the variable `app` in it.
Same idea as FLASK_APP=app.main:app in Flask.
"""

from fastapi import FastAPI

# TODO(Danny): create the tables on startup with a lifespan function.
#   from contextlib import asynccontextmanager
#
#   @asynccontextmanager
#   async def lifespan(app: FastAPI):
#       ...code here runs once at startup: Base.metadata.create_all(bind=engine)
#       yield
#       ...code here runs once at shutdown (nothing needed yet)
#
#   Then: app = FastAPI(title="Story Bank", lifespan=lifespan)
#   Flask equivalent: `with app.app_context(): db.create_all()` in your app factory.
#   Gotcha: tables only register on Base.metadata once models.py has been imported, so
#   create_all() can't see models it never loaded. Import it here even though you don't use
#   the name (`from app import models`), and add ruff's "noqa: F401" marker as a trailing
#   comment on that line to say the unused import is intentional (see tests/conftest.py).
app = FastAPI(title="Story Bank")


@app.get("/health")
def health() -> dict[str, str]:
    """Liveness check: returns ok if the API process is up."""
    return {"status": "ok"}
