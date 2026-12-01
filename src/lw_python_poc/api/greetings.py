"""Greetings REST endpoint."""

from fastapi import APIRouter, Query
from pydantic import BaseModel

from lw_python_poc.services.greetings import build_greeting

router = APIRouter(tags=["greetings"])


class GreetingResponse(BaseModel):
    """JSON response body for the greetings endpoint."""

    message: str


@router.get("/greetings", response_model=GreetingResponse)
def get_greeting(
    name: str | None = Query(default=None, description="Name to include in the greeting"),
) -> GreetingResponse:
    """Return a greeting message, optionally personalized with a name.

    Args:
        name: Optional query parameter with the recipient name.

    Returns:
        JSON object containing the greeting message.

    """
    return GreetingResponse(message=build_greeting(name))
