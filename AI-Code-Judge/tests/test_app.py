"""Tests for the Flask application's frontend and health routes."""


def test_root_serves_frontend(client):
    res = client.get("/", headers={"Accept": "text/html"})

    assert res.status_code == 200
    assert b"INSAREVIUW" in res.data


def test_root_keeps_api_response_for_non_browser_clients(client):
    res = client.get("/")

    assert res.status_code == 200
    assert res.get_json()["status"] == "running"


def test_frontend_pages_and_assets_are_served(client):
    login_page = client.get("/pages/login.html")
    main_script = client.get("/js/main.js")

    assert login_page.status_code == 200
    assert b'id="login-form"' in login_page.data
    assert main_script.status_code == 200


def test_health_endpoint(client):
    res = client.get("/api/health")

    assert res.status_code == 200
    assert res.get_json() == {"status": "ok"}
