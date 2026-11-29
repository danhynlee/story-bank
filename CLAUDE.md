# Story Bank — Instructions for Claude Code

## What this is
A personal app for storing and filtering STAR interview stories.
This is a **learning project**: Danny is practicing starting a full-stack app from scratch
(setup, architecture, and core logic). Understanding matters more than speed.
`SPEC.md` is the source of truth for scope and design decisions.

## Stack
- `frontend/` — Next.js (App Router) + TypeScript
- `backend/` — FastAPI + SQLite (ORM per SPEC.md)
- `.github/workflows/` — CI
- No Docker for now (planned as a separate later session); both apps run locally
- Dev environment: WSL2 Ubuntu, `~/projects/story-bank`, VS Code

## How we work
1. **Plan first.** Before writing anything, explain the approach and list the files you'll touch. Wait for my OK.
2. **Who writes what:**
   - **You may write in full:** CI workflows, config files (tsconfig, eslint, pyproject/requirements), scaffolding commands.
   - **I write:** models, schemas, API endpoints, React components, data fetching.
     For these, give me **stubs with TODO comments and hints**, not complete implementations.
     Only give a full solution if I explicitly say "show me".
   - **Tests:** you may draft them, but explain what each test checks and why.
3. **Small diffs.** One feature per step. Don't edit files outside the agreed plan.
4. **Teach as we go.** When a new concept comes up (e.g. App Router server vs client components, FastAPI dependency injection), explain it briefly and relate it to Flask/React/Postgres where you can.
5. **Review mode.** When I say "review", look at my code for bugs, edge cases, naming and security. Point to specific lines and explain; don't rewrite the code.
6. **Don't commit.** I write my own commit messages and commit.
7. **Ask when unsure.** If a change needs a decision that isn't in SPEC.md, ask me instead of choosing.

## Commands
<!-- Fill in as we go -->
- Run backend: (from `backend/`) `uv run uvicorn app.main:app --reload`
- Run frontend: (from `frontend/`) `npm run dev`
- Backend tests: (from `backend/`) `uv run pytest`
- Backend lint/format: (from `backend/`) `uv run ruff check .` and `uv run ruff format .` (CI uses `--check`)
- Frontend lint/typecheck: (from `frontend/`) `npm run lint`, then `npx next typegen && npx tsc --noEmit`
- CI: `.github/workflows/ci.yml` runs all of the above on every push and PR
