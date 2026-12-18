# Schemasplice

**A lightweight SQLite and Postgres schema diff tool that emits forward and rollback SQL migrations without an ORM. For small apps and migration tests that need reversible migrations outside Prisma or Drizzle.**

Small projects frequently need to keep a database schema in sync, but pulling in a full ORM just for migrations is overkill. Manual SQL migrations are tedious and error‑prone, and existing tools often lack rollback support. Schemasplice removes that friction by diffing SQLite or Postgres schemas and emitting reversible SQL migrations in a few lines of code.

## Example

<!-- A real command and its REAL pasted output. Run it first. -->

## Install

```bash
pip install -e ".[dev]"
```

## Usage

<!-- The 2-4 commands people actually need, one line each. -->

## How it works

<!-- 3-6 bullets: what it checks, computes or produces. -->

## Limitations

<!-- Honest and short: what it does NOT do, known gaps. -->

## Development

```bash
pip install -e ".[dev]"
pytest -q
ruff check .
```

## License

MIT -- see [LICENSE](LICENSE).
