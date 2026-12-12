from button_pi import gpio_stub


def _last_counters(socket_client):
    events = [e for e in socket_client.get_received() if e["name"] == "counters"]
    assert events, "no 'counters' event received"
    return events[-1]["args"][0]


def test_connect_sends_current_state(socket_client):
    assert _last_counters(socket_client) == {"10": 0, "18": 0}


def test_http_update_is_broadcast(client, socket_client):
    socket_client.get_received()
    client.post("/channels/18/increment")
    assert _last_counters(socket_client) == {"10": 0, "18": 1}


def test_button_press_is_counted_and_broadcast(app, socket_client):
    socket_client.get_received()
    app.extensions["button_monitor"].start()

    gpio_stub.simulate_edge(10)

    assert app.extensions["press_counter"].snapshot()[10] == 1
    assert _last_counters(socket_client) == {"10": 1, "18": 0}
