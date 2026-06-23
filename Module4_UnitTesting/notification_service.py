import urllib.request
import urllib.parse
import json

def send_welcome_email(email: str, name: str) -> dict:
    """Triggers an outbound HTTP API request to an external email service provider.

    In a real application, this executes a network call.
    If called during unit testing without mocking, it will trigger an actual HTTP request,
    which violates unit testing isolation guidelines.
    """
    # Simulate a network/outbound call failure to prove network isolation
    raise RuntimeError(
        f"Network call failed! Attempted to send email to {email} ({name}) "
        "via outbound HTTP request without mocking the HTTP/API layer."
    )
