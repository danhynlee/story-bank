"""Model-level tests: they talk to the ORM and the database directly, with no HTTP."""

import pytest
from sqlalchemy import func, select, text
from sqlalchemy.exc import IntegrityError

from app.models import Story, Tag, story_tags


def test_foreign_keys_enabled(db_session):
    # SQLite ignores foreign keys unless PRAGMA foreign_keys=ON runs per connection.
    assert db_session.execute(text("PRAGMA foreign_keys")).scalar() == 1


def test_story_defaults(db_session):
    story = Story(title="Led a migration")
    db_session.add(story)
    db_session.commit()

    assert story.id is not None
    assert (story.situation, story.task, story.action, story.result) == ("", "", "", "")
    assert story.created_at is not None
    assert story.updated_at is not None


def test_story_with_tags_round_trip(db_session):
    leadership = Tag(name="leadership")
    conflict = Tag(name="conflict")
    db_session.add(Story(title="Resolved a team dispute", tags=[leadership, conflict]))
    db_session.commit()

    story = db_session.scalars(select(Story)).one()
    assert {t.name for t in story.tags} == {"leadership", "conflict"}
    # back_populates: the other side of the relationship sees the story too
    assert [s.title for s in leadership.stories] == ["Resolved a team dispute"]


def test_deleting_story_keeps_shared_tag(db_session):
    shared = Tag(name="leadership")
    first = Story(title="First", tags=[shared])
    second = Story(title="Second", tags=[shared])
    db_session.add_all([first, second])
    db_session.commit()

    db_session.delete(first)
    db_session.commit()

    # The Tag row survives (no cascade="all, delete") and still belongs to the other story.
    assert db_session.scalars(select(Tag)).one().name == "leadership"
    assert [t.name for t in second.tags] == ["leadership"]


def test_database_cascade_removes_join_rows(db_session):
    db_session.add(Story(title="Story", tags=[Tag(name="ownership")]))
    db_session.commit()

    # Raw SQL bypasses the ORM, so only ON DELETE CASCADE + the PRAGMA can clean up story_tags.
    db_session.execute(text("DELETE FROM stories"))
    db_session.commit()

    count = db_session.scalar(select(func.count()).select_from(story_tags))
    assert count == 0


def test_tag_name_is_unique(db_session):
    db_session.add_all([Tag(name="leadership"), Tag(name="leadership")])

    with pytest.raises(IntegrityError):
        db_session.commit()
