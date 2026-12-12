import pytest

from button_pi import create_app, gpio_stub
from button_pi.config import TestConfig
from button_pi.extensions import socketio


@pytest.fixture
def app():
    gpio_stub.cleanup()
    app = create_app(TestConfig)
    yield app
    app.extensions["button_monitor"].stop()


@pytest.fixture
def client(app):
    return app.test_client()


@pytest.fixture
def socket_client(app, client):
    sio = socketio.test_client(app, flask_test_client=client)
    yield sio
    if sio.is_connected():
        sio.disconnect()


@pytest.fixture
def counter(app):
    return app.extensions["press_counter"]
