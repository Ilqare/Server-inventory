VALID = {"name": "web01", "ip": "10.0.0.5"}


def test_write_with_wrong_key_is_rejected(client):
    r = client.post("/servers", json=VALID, headers={"X-API-Key": "wrong"})
    assert r.status_code == 401


def test_write_without_key_is_rejected(client):
    client.headers.pop("X-API-Key")
    assert client.post("/servers", json=VALID).status_code == 401


def test_reading_does_not_need_a_key(client):
    client.headers.pop("X-API-Key")
    assert client.get("/servers").status_code == 200


def test_role_length_boundary(client):
    assert client.post("/servers", json={**VALID, "role": "r" * 50}).status_code == 201
    assert client.post("/servers", json={**VALID, "role": "r" * 51}).status_code == 422


def test_server_without_configured_key_rejects_all_writes(client, monkeypatch):
    monkeypatch.delenv("API_KEY")
    assert client.post("/servers", json=VALID).status_code == 401