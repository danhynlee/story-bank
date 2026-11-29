"""SQLAlchemy ORM models: Story, Tag, and the story_tags join table.

Names are fixed (tests import them): story_tags, Story, Tag; tables "stories", "tags",
"story_tags"; relationships Story.tags and Tag.stories.

SQLAlchemy 2.0 style: `name: Mapped[str] = mapped_column(...)`.
The Python type in Mapped[...] sets NOT NULL (Mapped[str]) vs nullable (Mapped[str | None]).
mapped_column(...) adds the column details (type length, unique, defaults).
"""

# TODO(Danny): imports. Roughly:
#   datetime, UTC (from datetime)
#   sqlalchemy: Column, DateTime, ForeignKey, String, Table, Text
#   sqlalchemy.orm: Mapped, mapped_column, relationship
#   Base from app.db


# TODO(Danny): story_tags join table (a plain Table, not a class: it has no data of its own)
#   story_tags = Table(
#       "story_tags",
#       Base.metadata,
#       Column("story_id", ForeignKey("stories.id", ondelete="CASCADE"), primary_key=True),
#       Column("tag_id", ...same idea, pointing at tags.id...),
#   )
#   Two primary_key=True columns = one composite primary key, so the same (story, tag)
#   pair can't be stored twice.
#   ondelete="CASCADE" is the database-level rule; it only works because of the PRAGMA in db.py.


# TODO(Danny): class Story(Base)
#   __tablename__ = "stories"
#   id: Mapped[int] = mapped_column(primary_key=True)
#   title: Mapped[str], String(200)
#   situation, task, action, result: Mapped[str], Text, default="" and server_default=""
#     default        -> Python fills it in when the ORM inserts a row
#     server_default -> becomes DEFAULT '' in the CREATE TABLE (covers raw SQL inserts)
#   created_at, updated_at: Mapped[datetime], DateTime(timezone=True),
#     default=lambda: datetime.now(UTC)
#     Pass a function, not datetime.now(UTC) itself, or every row gets the import-time value.
#     No onupdate: per SPEC, the PUT handler sets updated_at explicitly.
#   tags: Mapped[list["Tag"]] = relationship(secondary=story_tags, back_populates="stories")
#     NO cascade="all, delete": that would delete Tag rows shared with other stories.


# TODO(Danny): class Tag(Base)
#   __tablename__ = "tags"
#   id: Mapped[int] primary key
#   name: Mapped[str], String(50), unique=True
#   stories: Mapped[list["Story"]] = relationship(secondary=story_tags, back_populates="tags")
#   Lowercasing/trimming names happens in the schemas step, not here.
