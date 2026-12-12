def test_index_lists_every_channel(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b'data-channel="10"' in response.data
    assert b'data-channel="18"' in response.data


def test_increment_redirects_and_updates(client, counter):
    response = client.post("/channels/10/increment")
    assert response.status_code == 302
    assert counter.snapshot()[10] == 1


def test_decrement(client, counter):
    counter.increment(18)
    counter.increment(18)
    client.post("/channels/18/decrement")
    assert counter.snapshot()[18] == 1


def test_reset(client, counter):
    counter.increment(10)
    client.post("/reset")
    assert counter.snapshot() == {10: 0, 18: 0}


def test_unknown_channel_returns_404(client):
    assert client.post("/channels/99/increment").status_code == 404
    assert client.post("/channels/99/decrement").status_code == 404


def test_state_changing_routes_reject_get(client):
    assert client.get("/channels/10/increment").status_code == 405
    assert client.get("/reset").status_code == 405
