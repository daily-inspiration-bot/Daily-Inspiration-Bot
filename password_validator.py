import re


def validate_password(password: str) -> dict:
    """Validate password against strength requirements.

    Returns a dict with 'valid' (bool) and 'errors' (list of failed checks).
    """
    errors = []

    if len(password) < 8:
        errors.append("At least 8 characters")
    if not re.search(r"[A-Z]", password):
        errors.append("At least one uppercase letter")
    if not re.search(r"[a-z]", password):
        errors.append("At least one lowercase letter")
    if not re.search(r"[0-9]", password):
        errors.append("At least one number")
    if not re.search(r"[!@#$%^&*()_+\-=\[\]{};':\"\\|,.<>/?`~]", password):
        errors.append("At least one special character")

    return {"valid": len(errors) == 0, "errors": errors}


def format_validation_message(result: dict) -> str:
    """Format validation result into a user-friendly Telegram message."""
    if result["valid"]:
        return "Your password meets all the requirements!"
    lines = ["Your password does not meet the following requirements:\n"]
    for error in result["errors"]:
        lines.append(f"  - {error}")
    return "\n".join(lines)
