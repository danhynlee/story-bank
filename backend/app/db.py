"""Database setup: engine, Base, session factory, and the FastAPI session dependency.

Names below are fixed: tests and models.py import `Base`, and endpoints will use `get_db`.

Concepts:
- Engine: owns the connection pool. Create one per process (like one psycopg2 pool).
- Session: one unit of work. It tracks objects you add/change and writes them on commit().
  Create one per request, then close it.
"""

# TODO(Danny): imports. You'll need roughly:
#   os, pathlib.Path
#   sqlalchemy: create_engine, event, Engine (from sqlalchemy.engine)
#   sqlalchemy.orm: DeclarativeBase, sessionmaker, Session


# TODO(Danny): DATABASE_URL
#   - Read it from the environment (os.getenv("DATABASE_URL", default)).
#   - Default: an SQLite file next to this package, e.g. backend/story_bank.db.
#     Build it from Path(__file__) so it doesn't depend on which folder you run uvicorn from.
#     Format: f"sqlite:///{path}" (3 slashes + an absolute path that starts with "/").


# TODO(Danny): engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
#   Why check_same_thread=False: FastAPI runs plain `def` endpoints in a thread pool, so the
#   thread that opens a connection may not be the one that uses it. SQLite's Python driver
#   refuses that by default. It's safe here because each request gets its own session.


# TODO(Danny): Turn on SQLite foreign keys for every new connection.
#   SQLite ignores FOREIGN KEY / ON DELETE CASCADE unless each connection runs:
#       PRAGMA foreign_keys=ON
#   Use an event listener on the Engine *class* (not your `engine` instance):
#       @event.listens_for(Engine, "connect")
#       def _enable_sqlite_foreign_keys(dbapi_connection, connection_record): ...
#   Inside: open a cursor on dbapi_connection, execute the PRAGMA, close the cursor.
#   Listening on the class means the in-memory test engine gets it too.


# TODO(Danny): class Base(DeclarativeBase): pass
#   Every model in models.py inherits from Base. Base.metadata collects all their tables,
#   which is what create_all() uses.


# TODO(Danny): SessionLocal = sessionmaker(bind=engine, autoflush=False, expire_on_commit=False)
#   expire_on_commit=False: objects keep their loaded values after commit, so you can
#   return them from an endpoint without SQLAlchemy reloading them.


# TODO(Danny): def get_db() -> Iterator[Session]:   (Iterator from collections.abc)
#   A generator dependency: create a session, `yield` it, and close it in `finally`.
#   FastAPI runs the code before `yield` before your endpoint, and the code after it once the
#   response is done. Flask equivalent: open in a before_request, store on g.db, close in
#   teardown_appcontext. Endpoints will ask for it with `db: Session = Depends(get_db)`.
