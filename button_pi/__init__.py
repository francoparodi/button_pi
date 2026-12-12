"""Button Pi: count push-button presses on a Raspberry Pi and stream them live."""

from __future__ import annotations

import atexit

from flask import Flask

# `events` registers its Socket.IO handlers on import; it must be imported
# before `socketio.init_app` so they are attached to every app instance.
from button_pi import events, views
from button_pi.buttons import ButtonMonitor
from button_pi.config import Config
from button_pi.counter import PressCounter
from button_pi.extensions import socketio

__version__ = "1.0.1"


def create_app(config: type[Config] = Config) -> Flask:
    """Application factory."""
    app = Flask(__name__)
    app.config.from_object(config)

    socketio.init_app(app)

    counter = PressCounter(app.config["BUTTON_PINS"])
    app.extensions["press_counter"] = counter

    app.register_blueprint(views.bp)

    def notify_clients() -> None:
        # GPIO callbacks run outside any Flask context.
        with app.app_context():
            events.broadcast_counters()

    monitor = ButtonMonitor(counter, notify_clients, app.config["BUTTON_BOUNCE_MS"])
    app.extensions["button_monitor"] = monitor
    if app.config["GPIO_ENABLED"]:
        monitor.start()
        atexit.register(monitor.stop)

    return app
