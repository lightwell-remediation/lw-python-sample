# 📐 Conventions

Coding, documentation, and repository conventions for the Lightwell Python POC.

## 🐍 Python standards

| Rule | Value |
|------|-------|
| Python version | 3.12 |
| Maximum line length | 120 characters |
| Package layout | `src/lw_python_poc/` |
| Virtual environment | Required (`.venv/` at repository root) |
| Dependency declaration | `requirements.txt` (runtime), `requirements-dev.txt` (dev/test) |
| Package index | Lightwell Validated + Remediated (`pip.conf`) + PyPI fallback |

### Public methods and docstrings

Every public function, method, and class includes a docstring that describes:

- What the symbol does.
- Parameters and return values (when non-obvious).
- Raised exceptions (when applicable).

Use Google-style or NumPy-style docstrings consistently within a module.

### Imports and formatting

- Sort imports with `ruff` (isort rules enabled via `I` selector).
- Prefer explicit imports over wildcard imports.
- Keep modules focused: one primary responsibility per file.

## 📦 Dependency management

Declare Lightwell Network indexes once in `pip.conf`. Keep package names only in
`requirements.txt` and `requirements-dev.txt`. Authenticate with `~/.netrc`; do not put
credentials in `pip.conf`.

| Setting | URL |
|---------|-----|
| `index-url` (primary) | `https://packages.redhat.com/lightwell/python/validated/simple` |
| `extra-index-url` | `https://packages.redhat.com/lightwell/python/predisclosure/simple` |
| `extra-index-url` | `https://packages.redhat.com/lightwell/python/remediated/simple` |
| `extra-index-url` (fallback) | `https://pypi.org/simple/` |

Install runtime dependencies:

```bash
export PIP_CONFIG_FILE="$(pwd)/pip.conf"
pip install -r requirements.txt
```

Install development dependencies:

```bash
pip install -r requirements-dev.txt
```

See the [README Quick start](../README.md#-quick-start) for `~/.netrc` setup and how to
add a dependency.

## 📝 Documentation standards

All documentation files use **Markdown** (`.md`).

### File locations and naming

| Location | Format | Naming |
|----------|--------|--------|
| Repository root | `.md` | `README.md`, `AGENTS.md` |
| `docs/` | `.md` | **UPPERCASE** (e.g. `API.md`, `CONVENTIONS.md`) |

### Headings

- Use ATX headings (`#`, `##`, `###`).
- Include exactly one level-1 (`#`) title per file.
- **Every heading starts with an emoji.**

Example:

```markdown
# 🏗️ Architecture

## 🔌 API layer
```

### Prose style

| Context | Tense / mood | Example |
|---------|--------------|---------|
| Descriptions | Present tense | "The service validates the name parameter." |
| Instructions | Imperative | "Run `pytest` from the repository root." |
| Acronyms | Define on first use | "Application Programming Interface (API)" |
| Time references | Avoid unless dated | Do not write "currently" or "recently" |

### Code blocks and tables

- Use fenced code blocks with language tags (`bash`, `python`, `json`, `xml`).
- Use tables for structured comparisons (stack versions, file maps, option lists).
- Wrap prose longer than 120 characters for readable Git diffs.

## 🧪 Testing conventions

- Place tests under `tests/`.
- Name test files `test_<module>.py`.
- Name test functions `test_<behavior>`.
- Cover every public method in `src/lw_python_poc/services/` and API handlers.

## 🚫 Scope boundaries

Do not add the following unless explicitly requested:

- Database drivers or ORM layers.
- Message brokers or caches.
- Calls to external HTTP APIs.
- Authentication or authorization middleware.

## 📂 Source layout

```
src/lw_python_poc/
├── __init__.py
├── main.py              # Application bootstrap
├── api/
│   ├── __init__.py
│   └── greetings.py     # REST route definitions
└── services/
    ├── __init__.py
    └── greetings.py     # Greeting message business logic
```

Business logic lives in `services/`; HTTP concerns live in `api/`.
