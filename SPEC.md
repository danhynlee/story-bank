# Story Bank — Spec

## Goal
Store my STAR/Behavioral interivew responses and be able to tag them by topics for easy view and organization.

## MVP (session 1)
- [ ] Create, edit, and delete a story
- [ ] List all stories
- [ ] Filter the list by tag
- [ ] Frontend and backend both run locally with one command each
- [ ] CI on push: backend tests + frontend lint/typecheck

## Out of scope (for now)
- Auth / multiple users
- Deployment
- Docker (separate session later)
- Postgres (SQLite first)
- LLM "grade my answer" feature (stretch goal)
- Full-text search

## Data model (draft — edit it)
**Story**
| field | type | notes |
|---|---|---|
| id | int | primary key |
| title | str | required |
| situation | text | |
| task | text | |
| action | text | |
| result | text | |
| tags | ? | see decision #1 |
| created_at | datetime | |
| updated_at | datetime | |

## API (draft)
| method | route | purpose |
|---|---|---|
| GET | `/stories?tag=` | list, optional tag filter |
| GET | `/stories/{id}` | one story |
| POST | `/stories` | create |
| PUT or PATCH | `/stories/{id}` | update (decision #2) |
| DELETE | `/stories/{id}` | delete |
| GET | `/tags` | all tags, for the filter UI |

## Pages (draft)
- `/` — story list + tag filter
- `/stories/new` — create form
- `/stories/[id]` — view / edit

## Decisions to make before coding
Write your choice and a one-line reason for each. Ask Claude for trade-offs if you're stuck, but you make the call.

1. **Tag storage:** separate `tags` table + join table (many-to-many) vs. a JSON/text column on Story.
   *Hint: which one makes `GET /stories?tag=leadership` and `GET /tags` easier?*
   - Choice: separate table + join table. Filtering by tag is a simple join and `GET /tags` reads one table, vs. scanning every story's JSON. Tag names stored lowercased and trimmed, with a unique constraint.
2. **Update method:** PUT (replace the whole story) vs. PATCH (partial update).
   - Choice: PUT. The edit form always sends every field, so full replacement fits, and create/update share one input schema (separate response schema adds id, timestamps, tags). Tags on PUT replace the whole list.
3. **ORM:** SQLAlchemy 2.0 (industry standard) vs. SQLModel (made by FastAPI's author, less boilerplate).
   - Choice: SQLAlchemy 2.0 (`Mapped`/`mapped_column`, `select()`). Industry standard; keeps DB models separate from Pydantic schemas. Tables via `create_all()`, no Alembic yet.
4. **Data fetching in Next.js:** server components fetching from the API vs. client-side fetch in `useEffect`.
   *Hint: where does the request run in each case (Node server vs. browser), and what does that mean for CORS on the FastAPI side?*
   - Choice: hybrid. Server components for reads, a client component for writes, then `router.refresh()`. FastAPI gets `CORSMiddleware` for `http://localhost:3000`.
5. **Styling:** plain CSS modules vs. Tailwind.
   - Choice: Tailwind. Common with Next.js.
6. **Companies:** treat a target company as just another tag, or give it its own field?
   - Choice: tag. Most stories work across companies; "why this company" answers get the company tag + `why-company`.

## Done means
- Fresh clone → follow the README run steps → the app works
- CI is green
- README says what it is, how to run it, and one paragraph on the architecture, written by me

## Implementation notes
- `GET /tags` returns only tags with ≥1 story (with counts); no orphan cleanup.
- SQLite: enable `PRAGMA foreign_keys=ON` via engine connect listener.
- `Story.tags` uses `secondary=`; NO `cascade="all, delete"` (would delete shared Tag rows).
- Timestamps: server-set UTC (`datetime.now(UTC)`); response schema serializes with `Z`. PUT handler sets `updated_at` explicitly.
- `create_all()` only: model change = delete `story_bank.db` (in README; `*.db` gitignored).
- Versions pinned: `.nvmrc`, `.python-version`; CI reads both; `npm ci`, pinned requirements.