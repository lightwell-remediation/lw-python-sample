# 🌐 API

REST contract for the Greetings endpoint.

## 📋 Overview

| Item | Value |
|------|-------|
| Base path | `/greetings` |
| Methods | `GET` |
| Content type | `application/json` |
| Authentication | None |

## 🔗 Endpoint: GET /greetings

Returns a greeting message. The optional `name` query parameter personalizes the response.

### Query parameters

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `name` | string | No | Name to include in the greeting |

### Responses

#### 200 OK — success

| Field | Type | Description |
|-------|------|-------------|
| `message` | string | Greeting text |

**Without `name`:**

```json
{
  "message": "Hello World!"
}
```

**With `name=Ada`:**

```json
{
  "message": "Hello, Ada!"
}
```

### Examples

```bash
# Default greeting
curl -s "http://127.0.0.1:8000/greetings"

# Personalized greeting
curl -s "http://127.0.0.1:8000/greetings?name=Ada"
```

## 📖 OpenAPI

When implemented, FastAPI auto-generates an OpenAPI (Open API) schema at:

- Interactive docs: `http://127.0.0.1:8000/docs`
- OpenAPI JSON: `http://127.0.0.1:8000/openapi.json`

## ⚠️ Error handling (planned)

| Status | Condition |
|--------|-----------|
| 200 | Valid request |
| 422 | Invalid query parameter type (framework validation) |

No custom error responses are defined beyond framework defaults.

## 🔒 Security

This API does not implement authentication or authorization. Deploy behind appropriate
network controls if exposed beyond local development.
