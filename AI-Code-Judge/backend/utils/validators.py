"""
utils/validators.py — Request payload validation helpers.
"""
import re


SUPPORTED_LANGUAGES = {
    "python", "javascript", "typescript", "java",
    "cpp", "csharp", "go", "rust", "php", "ruby",
}

PERSONALITIES = {"friendly", "professional", "brutal", "hacker"}


def as_text(value) -> str:
    """Coerce JSON scalar values to text so bad input never raises AttributeError."""
    if value is None:
        return ""
    return value if isinstance(value, str) else str(value)


def _payload(data) -> dict:
    """Routes pass the decoded JSON body; non-object bodies become an empty dict."""
    return data if isinstance(data, dict) else {}


def validate_judge_request(data: dict) -> list[str]:
    """Return a list of error strings (empty = valid)."""
    data = _payload(data)
    errors = []

    code = data.get("code")
    if not isinstance(code, str):
        errors.append("code must be a string.")
    elif not code.strip():
        errors.append("code is required and cannot be empty.")
    elif len(code) > 50_000:
        errors.append("code exceeds maximum size of 50,000 characters.")

    language = data.get("language")
    if not isinstance(language, str):
        errors.append("language must be a string.")
    elif not language.strip():
        errors.append("language is required.")
    elif language.strip().lower() not in SUPPORTED_LANGUAGES:
        errors.append(
            f"Unsupported language '{language}'. "
            f"Supported: {', '.join(sorted(SUPPORTED_LANGUAGES))}"
        )

    personality = data.get("personality", "friendly")
    if not isinstance(personality, str):
        errors.append("personality must be a string.")
    elif personality.strip() not in PERSONALITIES:
        errors.append(
            f"Invalid personality '{personality}'. "
            f"Choose from: {', '.join(sorted(PERSONALITIES))}"
        )

    return errors


def validate_register_request(data: dict) -> list[str]:
    data = _payload(data)
    errors = []

    username = as_text(data.get("username")).strip()
    if not username:
        errors.append("username is required.")
    elif not re.match(r'^[a-zA-Z0-9_]{3,32}$', username):
        errors.append("username must be 3–32 characters and contain only letters, numbers, or underscores.")

    email = as_text(data.get("email")).strip()
    if not email:
        errors.append("email is required.")
    elif not re.match(r'^[^@\s]+@[^@\s]+\.[^@\s]+$', email):
        errors.append("email is not valid.")

    password = data.get("password")
    if not isinstance(password, str) or not password:
        errors.append("password is required.")
    elif len(password) < 8:
        errors.append("password must be at least 8 characters.")

    return errors


def validate_login_request(data: dict) -> list[str]:
    data = _payload(data)
    errors = []

    email    = data.get("email")
    password = data.get("password")

    if not isinstance(email, str) or not email.strip():
        errors.append("email or username is required.")
    if not isinstance(password, str) or not password:
        errors.append("password is required.")

    return errors
