def test_create_server(client):
    r = client.post("/servers", json={"name": "web01", "ip": "10.0.0.5", "role": "web"})
    assert r.status_code == 201
    assert r.json()["name"] == "web01"


def test_invalid_ip_is_rejected(client):
    r = client.post("/servers", json={"name": "bad", "ip": "999.1.1.1"})
    assert r.status_code == 422


def test_empty_name_boundary(client):
    r = client.post("/servers", json={"name": "", "ip": "10.0.0.6"})
    assert r.status_code == 422


def test_name_length_limit(client):
    assert client.post("/servers", json={"name": "a" * 50, "ip": "10.0.0.7"}).status_code == 201
    assert client.post("/servers", json={"name": "a" * 51, "ip": "10.0.0.7"}).status_code == 422


def test_get_missing_server_returns_404(client):
    assert client.get("/servers/9999").status_code == 404


def test_list_is_empty_on_fresh_database(client):
    assert client.get("/servers").json() == []


def test_update_server(client):
    created = client.post("/servers", json={"name": "web01", "ip": "10.0.0.5"}).json()
    r = client.put(f"/servers/{created['id']}", json={"name": "web02", "ip": "10.0.0.8"})
    assert r.status_code == 200
    assert r.json()["name"] == "web02"


def test_delete_server(client):
    created = client.post("/servers", json={"name": "web01", "ip": "10.0.0.5"}).json()
    assert client.delete(f"/servers/{created['id']}").status_code == 204
    assert client.get(f"/servers/{created['id']}").status_code == 404