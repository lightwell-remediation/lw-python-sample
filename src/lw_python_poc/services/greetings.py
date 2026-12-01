"""Greeting message service.

Pure Python logic to build greeting messages from an optional name parameter.
"""


def build_greeting(name: str | None) -> str:
    """Build a greeting message from an optional name.

    Args:
        name: Optional name to personalize the greeting.

    Returns:
        ``Hello World!`` when name is absent or blank; otherwise ``Hello, {name}!``.

    """
    if name and name.strip():
        return f"Hello, {name.strip()}!"
    return "Hello World!"
