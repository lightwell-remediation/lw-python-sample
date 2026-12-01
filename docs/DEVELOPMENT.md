# 🛠️ Development

Local setup, build, test, package, and run instructions.

## 📋 Prerequisites

| Tool | Version | Notes |
|------|---------|-------|
| Python | 3.12 | See `.python-version` |
| pip | Latest compatible with Python 3.12 | Bundled with Python |
| git | Any recent version | Clone and version control |

## 🐍 Virtual environment

Create and activate a virtual environment at the repository root:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
```

On Windows (PowerShell):

```powershell
python3.12 -m venv .venv
.venv\Scripts\Activate.ps1
```

Confirm the active interpreter:

```bash
python --version
which python
```

Expected output includes Python 3.12.x and a path inside `.venv/`.

## 📦 Install dependencies

Indexes are declared once in `pip.conf`. Add package names only to `requirements.txt`
and `requirements-dev.txt`; pip resolves them from those indexes.

| Role | Index | Authentication |
|------|-------|----------------|
| Primary (`index-url`) | Lightwell Validated | `~/.netrc` |
| Extra | Lightwell Predisclosure | `~/.netrc` |
| Extra | Lightwell Remediated | `~/.netrc` |
| Extra (fallback) | Public PyPI (`pypi.org`) | None |

pip searches all configured indexes. Packages missing on Lightwell install from the
public PyPI fallback.

See the [README Quick start](../README.md#-quick-start) for repository URLs and
Predisclosure.

### 🔐 Lightwell authentication

Store the Lightwell Network service account in `~/.netrc` (create the file if needed):

```
machine packages.redhat.com
login <service_account_username>
password <service_account_token>
```

`<service_account_username>` uses the format `XXXXXXX|service-account-name`. Restrict
permissions with `chmod 600 ~/.netrc`.

Do not commit `.netrc` or embed credentials in `pip.conf`.

### 📥 Install packages

Point pip at this repository's index list, then install:

```bash
export PIP_CONFIG_FILE="$(pwd)/pip.conf"
pip install -r requirements.txt
pip install -r requirements-dev.txt
```

To skip the export in later shells, copy the config into the virtual environment:

```bash
cp pip.conf .venv/pip.conf
```

Verify packages:

```bash
pip list
```

## 🏗️ Build and package

This project uses a `src/` layout. No compile step is required for pure Python.

To build a source distribution (when `setup` metadata is added later):

```bash
pip install build
python -m build
```

For day-to-day development, editable installs may be used once packaging metadata exists:

```bash
pip install -e ".[dev]"
```

## 🧪 Run tests

Execute the full test suite from the repository root:

```bash
pytest
```

Run with verbose output:

```bash
pytest -v
```

Run a single test file:

```bash
pytest tests/test_greetings.py
```

Configuration lives in `pyproject.toml` under `[tool.pytest.ini_options]`.

## ▶️ Run locally

Start the ASGI (Asynchronous Server Gateway Interface) server after implementation:

```bash
uvicorn lw_python_poc.main:app --reload --host 127.0.0.1 --port 8000
```

Verify the endpoint:

```bash
curl -s "http://127.0.0.1:8000/greetings"
curl -s "http://127.0.0.1:8000/greetings?name=Ada"
```

Open interactive API docs:

`http://127.0.0.1:8000/docs`

## 🔍 Lint and format (optional)

When `ruff` is installed via `requirements-dev.txt`:

```bash
ruff check src tests
ruff format src tests
```

Line length is 120 characters per `pyproject.toml`.

## 📁 Workflow summary

| Step | Command |
|------|---------|
| 1. Create venv | `python3.12 -m venv .venv` |
| 2. Activate venv | `source .venv/bin/activate` |
| 3. Point pip at indexes | `export PIP_CONFIG_FILE="$(pwd)/pip.conf"` (skip if `.venv/pip.conf` exists) |
| 4. Install deps | `pip install -r requirements.txt -r requirements-dev.txt` |
| 5. Run tests | `pytest` |
| 6. Start API | `uvicorn lw_python_poc.main:app --reload` |

## 📝 Implementation status

The Greetings API is implemented. Layers follow `docs/ARCHITECTURE.md`:

- `services/greetings.py` — greeting message logic
- `api/greetings.py` — `GET /greetings` route
- `main.py` — FastAPI application bootstrap
- `tests/test_greetings.py` — service and endpoint tests
