# 👋 Lightwell Python POC

![Lightwell Logo](Lightwell.jpeg) by ![Red Hat and IBM](RedHat_IBM.jpeg)

Simple Python 3.12 REST API that exposes a Greetings endpoint.

## ✨ Features

- `GET /greetings` returns a greeting message.
- Optional `name` query parameter personalizes the response.
- Default message when `name` is omitted: `Hello World!`.

## 🧱 Technology

| Component | Choice |
|-----------|--------|
| Python | 3.12 |
| REST framework | FastAPI |
| ASGI server | Uvicorn |
| Tests | pytest |
| Dependencies | `requirements.txt` |
| Package index | Lightwell Validated + Remediated (`pip.conf`) + PyPI fallback |

## 🚀 Quick start

### 📦 Indexes (declared in `pip.conf`)

| Role | Repository | URL |
|------|------------|-----|
| Primary (`index-url`) | Lightwell Validated | `https://packages.redhat.com/lightwell/python/validated/simple` |
| Extra | Lightwell Predisclosure | `https://packages.redhat.com/lightwell/python/predisclosure/simple` |
| Extra | Lightwell Remediated | `https://packages.redhat.com/lightwell/python/remediated/simple` |
| Extra (fallback) | Public PyPI | `https://pypi.org/simple/` |

pip searches all configured indexes and installs the best matching version. Validated
is the default source. Remediated supplies patched builds (`.rhlw-*` suffix) when they
exist. Public PyPI covers packages that Lightwell does not publish (for example
`cyclonedx-bom`).

### 🔐 Authenticate once (`~/.netrc`)

Create a Lightwell Network service account, then store credentials in `~/.netrc` so pip
authenticates without embedding tokens in URLs or in this repository:

```text
machine packages.redhat.com
login <service_account_username>
password <service_account_token>
```

`<service_account_username>` uses the format `XXXXXXX|service-account-name`. Restrict
the file permissions:

```bash
chmod 600 ~/.netrc
```

Do not commit `.netrc` or put credentials in `pip.conf`.

Create the service account from the Lightwell Network documentation topic
**Create a Lightwell Network service account**.

### 🐍 Create a virtual environment and install

```bash
python3.12 -m venv .venv
source .venv/bin/activate

# Point pip at this repository's index list (Validated + Remediated + PyPI fallback)
export PIP_CONFIG_FILE="$(pwd)/pip.conf"
cp pip.conf .venv/pip.conf

pip install -r requirements.txt -e .
pip install -r requirements-dev.txt
```

pip then reads `$VIRTUAL_ENV/pip.conf` automatically while the venv is active.

Confirm pip is using the Lightwell indexes:

```bash
pip config list
```

### ➕ Add a dependency

Edit `requirements.txt` (runtime) or `requirements-dev.txt` (dev/test) with the package
name only:

```text
pylint==4.0.8
```

Install again (with `PIP_CONFIG_FILE` set, or with `.venv/pip.conf` in place):

```bash
pip install -r requirements-dev.txt
```

## 👨‍💻 Develop locally

Follow these steps to build, test, and run the application as a developer.

### 📋 Prerequisites

| Tool | Version |
|------|---------|
| Python | 3.12 (see `.python-version`) |
| pip | Bundled with Python 3.12 |

### 🔧 Setup and install

Complete the [Quick start](#-quick-start) steps first: create `.venv`, configure
`~/.netrc`, point pip at `pip.conf`, and install dependencies.

Confirm the active interpreter points to the virtual environment:

```bash
python --version
which python
```

### 🔍 Lint (optional)

Run **Ruff** for fast style and import checks:

```bash
ruff check src tests
ruff format --check src tests
```

Run **Pylint** for deeper static analysis:

```bash
pylint src/lw_python_poc tests
```

Confirm pip installed that Remediated artifact:

```bash
pip show pylint
```

### 🧪 Test

Run the full unit test suite from the repository root:

```bash
pytest -v
```

Run a single test file:

```bash
pytest tests/test_greetings.py -v
```

### ▶️ Run

Start the ASGI (Asynchronous Server Gateway Interface) server:

```bash
uvicorn lw_python_poc.main:app --reload --host 127.0.0.1 --port 8000
```

Interactive API docs are available at `http://127.0.0.1:8000/docs`.

### 🌐 Test the endpoint

With the server running, verify the Greetings endpoint using `curl`:

```bash
# Default greeting (no name parameter)
curl -s "http://127.0.0.1:8000/greetings"

# Personalized greeting
curl -s "http://127.0.0.1:8000/greetings?name=Ada"
```

Expected responses:

```json
{"message":"Hello World!"}
```

```json
{"message":"Hello, Ada!"}
```

Show response headers and status code:

```bash
curl -i "http://127.0.0.1:8000/greetings"
curl -i "http://127.0.0.1:8000/greetings?name=Ada"
```

### 📁 Developer workflow

| Step | Command |
|------|---------|
| 1. Activate venv | `source .venv/bin/activate` |
| 2. Point pip at indexes | `export PIP_CONFIG_FILE="$(pwd)/pip.conf"` (skip if `.venv/pip.conf` exists) |
| 3. Install deps | `pip install -r requirements.txt -r requirements-dev.txt` |
| 4. Lint | `ruff check src tests` then `pylint src/lw_python_poc tests` |
| 5. Test | `pytest -v` |
| 6. Run | `uvicorn lw_python_poc.main:app --reload --host 127.0.0.1 --port 8000` |
| 7. Verify | `curl -s "http://127.0.0.1:8000/greetings"` |

## 📦 Build, package, and SBOM

This section covers creating distributable artifacts and a **Software Bill of Materials
(SBOM)** for supply-chain visibility.

### 🏗️ Build distributable packages

Install the build frontend:

```bash
pip install build
```

Create source and wheel distributions under `dist/`:

```bash
python -m build --outdir dist
```

List generated artifacts:

```bash
ls -la dist/
```

Typical outputs:

| File | Description |
|------|-------------|
| `lw_python_poc-0.1.0.tar.gz` | Source distribution (sdist) |
| `lw_python_poc-0.1.0-py3-none-any.whl` | Wheel for installation |

Install the built wheel locally:

```bash
pip install dist/lw_python_poc-0.1.0-py3-none-any.whl
```

### 📋 Generate the SBOM

#### 📋 Using cyclonedx-bom

Install the CycloneDX BOM generator for Python (`cyclonedx-bom` provides the
`cyclonedx-py` command-line tool):

```bash
PIP_CONFIG_FILE=pip.conf pip install cyclonedx-bom
```

> The `cyclonedx-bom` package is installed from the public PyPI fallback when it is not
> mirrored on Lightwell. See [Package index](#-package-index).

Generate an SBOM from `requirements.txt` (runtime dependencies):

```bash
cyclonedx-py requirements \
  -i requirements.txt \
  --sv 1.6 \
  -o dist/lw_python_poc-0.1.0.cyclonedx.json
```

Inspect the SBOM:

```bash
ls -la dist/lw_python_poc-0.1.0.cyclonedx.json
```

#### 🔍 Using syft

Generate using CycloneDX format:

```bash
syft scan dir:. -o cyclonedx-json@1.6 > dist/lw_python_poc-0.1.0.syft.cyclonedx.json
```

Generate using SPDX format:

```bash
syft scan dir:. -o spdx-json > dist/lw_python_poc-0.1.0.syft.spdx.json
```

#### Checking dependencies SPDX

Each dependency available in the Lightwell Network Python Validated repository provides a SBOM (in SPDX format).

To check the information of one of those dependencies, run the command:

Example for the `fastapi` dependency:

```bash
pip show --files fastapi
```

The SBOM provided is available in the route:

```bash
cat .venv/lib64/python3.12/site-packages/fastapi-0.141.0.dist-info/sboms/redhat.spdx.json
```

### 📁 Packaging workflow

| Step | Command |
|------|---------|
| 1. Activate venv | `source .venv/bin/activate` |
| 2. Install build tools | `PIP_CONFIG_FILE=pip.conf pip install build cyclonedx-bom` |
| 3. Build packages | `python -m build --outdir dist` |
| 4. Generate SBOM | `cyclonedx-py requirements -i requirements.txt -o dist/sbom-requirements.cyclonedx.json` |
| 5. Verify outputs | `ls -la dist/` |

## 📁 Project layout

```
.
├── AGENTS.md              # AI agent and contributor guide
├── llms.txt               # Machine-readable project index
├── pip.conf               # Lightwell Validated + Remediated indexes (plus PyPI fallback)
├── pyproject.toml         # Tooling settings (line length, pytest)
├── requirements.txt       # Runtime dependencies
├── requirements-dev.txt   # Development and test dependencies
├── docs/                  # Documentation (Markdown, uppercase names)
├── src/lw_python_poc/     # Application source
└── tests/                 # Unit tests
```

## 📚 Documentation

| Document | Description |
|----------|-------------|
| [docs/ARCHITECTURE.md](./docs/ARCHITECTURE.md) | System design and module boundaries |
| [docs/API.md](./docs/API.md) | REST endpoint contract |
| [docs/CONVENTIONS.md](./docs/CONVENTIONS.md) | Coding and documentation standards |
| [docs/DEVELOPMENT.md](./docs/DEVELOPMENT.md) | Local build, test, and run steps |
| [AGENTS.md](./AGENTS.md) | Instructions for AI coding agents |

## 📦 Package index

Indexes are declared once in `pip.conf`. `requirements.txt` lists package names only.

| Role | Index | URL | Authentication |
|------|-------|-----|----------------|
| Primary | Lightwell Validated | `https://packages.redhat.com/lightwell/python/validated/simple` | `~/.netrc` |
| Extra | Lightwell Remediated | `https://packages.redhat.com/lightwell/python/remediated/simple` | `~/.netrc` |
| Extra | Lightwell Predisclosure | `https://packages.redhat.com/lightwell/python/predisclosure/simple` | `~/.netrc` |
| Extra | Public PyPI | `https://pypi.org/simple/` | None |

pip searches all configured indexes. Packages available on Lightwell resolve from
Validated or Remediated; packages missing on Lightwell (for example `cyclonedx-bom`)
install from the public PyPI fallback.

Do not put credentials in `pip.conf`. See [Quick start](#-quick-start) and
[docs/DEVELOPMENT.md](./docs/DEVELOPMENT.md).
