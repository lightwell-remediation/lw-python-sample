# 🤖 Agent Guide — Lightwell Python POC

This file defines how AI agents and contributors work in this repository.

## 📋 Project summary

| Item | Value |
|------|-------|
| Language | Python 3.12 |
| Type | Simple REST API (Greetings endpoint) |
| Package layout | `src/lw_python_poc/` |
| Dependency file | `requirements.txt` |
| Package index | Lightwell Validated + Remediated (`pip.conf`) + PyPI fallback |
| Line length | 120 characters |
| Documentation | Markdown under `docs/` (uppercase names) |

## 🎯 Scope

- Expose one REST endpoint that returns a greeting message.
- Accept an optional name query parameter; default to `Hello World!`.
- No database, message queues, or external API integrations.
- Unit tests cover all public Python methods once implemented.

## 📁 Repository map

| Path | Purpose |
|------|---------|
| `src/lw_python_poc/` | Application source (not yet implemented) |
| `src/lw_python_poc/api/` | HTTP route definitions |
| `src/lw_python_poc/services/` | Business logic (greeting message builder) |
| `tests/` | Unit tests (`pytest`) |
| `docs/` | Project documentation (Markdown, uppercase filenames) |
| `requirements.txt` | Runtime dependencies |
| `requirements-dev.txt` | Development and test dependencies |
| `pip.conf` | Lightwell Validated + Remediated indexes + public PyPI fallback |
| `pyproject.toml` | Tooling configuration (line length, test paths) |

## ✅ Conventions agents must follow

1. Read `docs/CONVENTIONS.md` before editing code or documentation.
2. Use a Python 3.12 virtual environment for all local commands.
3. Configure `~/.netrc` for `packages.redhat.com`, export
   `PIP_CONFIG_FILE="$(pwd)/pip.conf"` (or copy `pip.conf` to `.venv/pip.conf`), then
   install with `pip install -r requirements.txt`.
4. Keep lines at or below 120 characters in Python and Markdown.
5. Add docstring comments to every public function, method, and class.
6. Use present tense in documentation; use imperative mood for instructions.
7. Start every Markdown heading with an emoji.
8. Do not add integrations (database, caches, third-party APIs) unless requested.
9. Add or update unit tests when implementing public methods.
10. Prefer minimal, focused changes; match existing layout and naming.

## 🔐 Lightwell PyPI authentication

Lightwell Validated and Remediated require a service account. Store credentials in
`~/.netrc` (`machine packages.redhat.com`). The public PyPI fallback in `pip.conf` does
not require authentication.

Never commit `.netrc` or hardcode credentials in `pip.conf`. Indexes are declared in
`pip.conf`; keep package names only in `requirements*.txt`.

## 🚫 Out of scope (unless explicitly requested)

- Authentication or authorization
- Persistence layers
- Container or cloud deployment manifests
- CI/CD pipeline configuration

## 🔧 Expected implementation order

1. `services/greetings.py` — pure greeting message logic (unit-testable).
2. `api/greetings.py` — REST route wiring.
3. `main.py` — application bootstrap.
4. `tests/test_greetings.py` — service and API tests.

## 📚 Reference documents

- [README.md](./README.md) — quick start
- [docs/ARCHITECTURE.md](./docs/ARCHITECTURE.md) — system design
- [docs/API.md](./docs/API.md) — endpoint contract
- [docs/CONVENTIONS.md](./docs/CONVENTIONS.md) — coding and doc standards
- [docs/DEVELOPMENT.md](./docs/DEVELOPMENT.md) — build, test, run locally
- [llms.txt](./llms.txt) — compact machine-readable project index
