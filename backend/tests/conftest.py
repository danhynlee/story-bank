"""Shared pytest fixtures. pytest finds conftest.py automatically; no import needed in tests."""

from collections.abc import Iterator

import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from sqlalchemy.pool import StaticPool

from app import models  # noqa: F401  (registers the tables on Base.metadata)
from app.db import Base


@pytest.fixture
def db_session() -> Iterator[Session]:
    """A fresh, empty in-memory SQLite database for each test.

    "sqlite://" with no path = in-memory. Each new connection to it would normally get its
    own empty database, so StaticPool forces every use to share one connection.
    Never touches backend/story_bank.db.
    """
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    Base.metadata.create_all(engine)
    session = Session(engine)
    try:
        yield session
    finally:
        session.close()
        engine.dispose()
