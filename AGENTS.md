# shiftscheduler

Constraint-based shift scheduling engine. Python 3.13, uv, src layout.

## Commands
- Install: `uv sync`
- Auto-format: `uv run ruff format .`
- Single test: `uv run pytest tests/path.py::test_name`

## Definition of done
All of these pass:
- `uv run ruff check .`
- `uv run ruff format --check .`
- `uv run mypy src tests`
- `uv run pytest`

New behavior has tests. No `# type: ignore` or `# noqa` without a comment explaining why.

## Architecture rules
- Layers: `solver` -> `constraints` -> `domain`. Imports only point that direction.
- `domain/` is pure: no I/O, no framework or DB imports. Stdlib only.
- Domain objects are immutable: `@dataclass(frozen=True, slots=True)`.
- Pydantic is for boundaries only (config files, API), never inside `domain/`.
- The solver must be deterministic: same input → same output. No unseeded
  randomness; never iterate a `set` where order affects the result.

## Ownership — IMPORTANT
- `domain/`, `constraints/`, and the core solver/fairness code are human-written.
  In those paths, review, explain, and suggest only. Do not write implementation code.
- Never modify existing tests to make them pass. If a test looks wrong, stop and say why.

## Workflow
- Feature work starts from a spec in `docs/specs/`. Read it first. If it's
  ambiguous, ask instead of guessing.
- Stay in scope: no drive-by refactors, no new dependencies without asking.
- Commits: imperative subject ≤ 72 chars, with a `Co-Authored-By` trailer.

## Domain vocabulary
- **Slot**: a date + period (`AM`, `PM`, `EVE`). The atomic scheduling unit.
- **ShiftType**: a kind of work (e.g. clinic, on-call) with eligibility requirements.
- **Assignment**: a person placed in a shift type at a location for a slot.
- **Rider**: an assignment attached to a host assignment; it does not occupy its own slot.
- **Block**: a multi-day assignment that can't be split; the person must be free for all of it.
