"""
test_validation.py — Regression tests for malformed request payloads.
"""

from ai.parser import parse_ai_response
from backend.models.commit import Commit
from backend.models.judgment import Judgment


def test_judge_rejects_non_string_language(client):
    res = client.post("/api/judge", json={"language": 123, "code": "print(1)"})
    assert res.status_code == 400
    assert "language must be a string" in res.get_json()["error"]


def test_judge_accepts_padded_language(client):
    res = client.post("/api/judge", json={"language": " python ", "code": "print(1)"})
    assert res.status_code == 200


def test_judge_normalizes_personality(client, app):
    res = client.post("/api/judge", json={
        "language":    "python",
        "code":        "print(1)",
        "personality": " brutal ",
    })
    assert res.status_code == 200

    with app.app_context():
        judgment = app.extensions["sqlalchemy"].session.get(
            Judgment, res.get_json()["judgment_id"]
        )
        assert judgment.personality == "brutal"


def test_register_rejects_non_string_fields(client):
    res = client.post("/api/auth/register", json={
        "username": 123,
        "email":    456,
        "password": 789,
    })
    assert res.status_code == 400

    res = client.post("/api/auth/register", json={
        "username": "numericpw",
        "email":    "numericpw@example.com",
        "password": 12345678,
    })
    assert res.status_code == 400


def test_login_rejects_non_string_password(client):
    res = client.post("/api/auth/login", json={"email": 123, "password": 456})
    assert res.status_code == 400


def test_github_rejects_null_url(client):
    res = client.post("/api/github/analyse", json={"url": None})
    assert res.status_code == 400


def test_parser_defaults_are_not_shared():
    high = parse_ai_response(
        '{"overall_score": 95, "scores": {"quality": 9, "readability": 9, '
        '"security": 9, "performance": 9, "maintainability": 9, "bug_risk": 9}}'
    )
    assert high["scores"]["quality"] == 9

    fallback = parse_ai_response("not json")
    assert fallback["scores"]["quality"] == 5


def test_commit_uses_authenticated_user(client, app, auth_headers, registered_user):
    res = client.post("/api/history/commit", headers=auth_headers, json={
        "user_id":        999,  # must be ignored
        "file_name":     "app.py",
        "commit_hash":   "abc1234",
        "commit_message": "Auto: app.py",
    })
    assert res.status_code == 201

    with app.app_context():
        commit = app.extensions["sqlalchemy"].session.get(Commit, res.get_json()["id"])
        assert commit.user_id == registered_user["user"]["id"]
