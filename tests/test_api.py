from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_create_server():
    r = client.post("/servers", json={"name": "web01", "ip": "10.0.0.5", "role": "web"})
    assert r.status_code == 201
    assert r.json()["name"] == "web01"


def test_invalid_ip_is_rejected():
    r = client.post("/servers", json={"name": "bad", "ip": "999.1.1.1"})
    assert r.status_code == 422


def test_empty_name_boundary():
    r = client.post("/servers", json={"name": "", "ip": "10.0.0.6"})
    assert r.status_code == 422


def test_name_length_limit():
    assert client.post("/servers", json={"name": "a" * 50, "ip": "10.0.0.7"}).status_code == 201
    assert client.post("/servers", json={"name": "a" * 51, "ip": "10.0.0.7"}).status_code == 422


def test_get_missing_server_returns_404():
    assert client.get("/servers/9999").status_code == 404