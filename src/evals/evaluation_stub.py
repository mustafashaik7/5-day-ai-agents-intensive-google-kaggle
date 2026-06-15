"""Placeholder agent evaluation utilities."""


def evaluate_response(response: str) -> dict:
    """Return placeholder evaluation metrics."""
    return {
        "response_length": len(response),
        "has_content": bool(response.strip()),
        "status": "placeholder",
    }
