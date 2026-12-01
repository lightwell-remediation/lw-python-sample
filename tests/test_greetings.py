"""Unit tests for the Greetings service and API."""

import pytest
from fastapi.testclient import TestClient

from lw_python_poc.main import app
from lw_python_poc.services.greetings import build_greeting


class TestBuildGreeting:
    """Tests for the greeting message service."""

    def test_default_greeting_without_name(self) -> None:
        """Return the default message when name is not provided."""
        assert build_greeting(None) == "Hello World!"

    def test_personalized_greeting_with_name(self) -> None:
        """Return a personalized message when name is provided."""
        assert build_greeting("Ada") == "Hello, Ada!"

    def test_strips_whitespace_from_name(self) -> None:
        """Strip leading and trailing whitespace from the name."""
        assert build_greeting("  Ada  ") == "Hello, Ada!"

    def test_blank_name_returns_default(self) -> None:
        """Return the default message when name is empty or whitespace."""
        assert build_greeting("") == "Hello World!"
        assert build_greeting("   ") == "Hello World!"


@pytest.fixture
def client() -> TestClient:
    """Provide a FastAPI test client for the application."""
    return TestClient(app)


class TestGreetingsEndpoint:
    """Tests for the GET /greetings endpoint."""

    def test_get_greeting_default(self, client: TestClient) -> None:
        """Return the default greeting when the name parameter is omitted."""
        response = client.get("/greetings")

        assert response.status_code == 200
        assert response.json() == {"message": "Hello World!"}

    def test_get_greeting_with_name(self, client: TestClient) -> None:
        """Return a personalized greeting when the name parameter is provided."""
        response = client.get("/greetings", params={"name": "Ada"})

        assert response.status_code == 200
        assert response.json() == {"message": "Hello, Ada!"}
