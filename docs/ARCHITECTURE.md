# 🏗️ Architecture

High-level design of the Lightwell Python Greetings API.

## 🎯 Purpose

The application exposes a single REST endpoint that returns a greeting message. An optional
`name` query parameter personalizes the response. When `name` is absent, the API returns
`Hello World!`.

No database, message queue, or external API integration is part of this design.

## 🧩 Component overview

```mermaid
flowchart LR
    Client[HTTP Client] --> API[api/greetings.py]
    API --> Service[services/greetings.py]
    Service --> API
    API --> Client
```

| Layer | Module | Responsibility |
|-------|--------|----------------|
| Entry point | `main.py` | Create the ASGI application and register routes |
| API | `api/greetings.py` | Parse HTTP input, call service, return JSON |
| Service | `services/greetings.py` | Build greeting message from optional name |
| Tests | `tests/test_greetings.py` | Unit tests for service and API behavior |

## 🔌 Technology choices

| Component | Library | Role |
|-----------|---------|------|
| REST framework | FastAPI | Route definitions and OpenAPI (Open API) schema |
| ASGI server | Uvicorn | Local development and production serving |
| Test runner | pytest | Unit and integration-style API tests |
| HTTP test client | httpx | Call endpoints in tests |

## 📁 Module boundaries

### `services/greetings.py`

Pure Python logic with no HTTP dependencies. Accepts an optional name and returns the
greeting string. This module is the primary target for unit tests.

### `api/greetings.py`

Defines the `GET /greetings` route. Validates query parameters, delegates to the service,
and serializes the response as JSON.

### `main.py`

Instantiates the FastAPI application object and includes the greetings router.

## 🔄 Request flow

1. Client sends `GET /greetings` with an optional `name` query parameter.
2. The API layer extracts `name` (may be `None`).
3. The service layer builds the greeting message.
4. The API layer returns `{"message": "<greeting>"}` with HTTP 200.

## 🚫 Non-goals

- Persistent storage
- User authentication
- Rate limiting or API gateways
- Background jobs or event processing

## 📈 Future extension points

If requirements grow, extend in this order:

1. Add new service modules under `services/`.
2. Add matching routers under `api/`.
3. Register routers in `main.py`.
4. Add tests before merging new behavior.
