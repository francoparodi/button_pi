"""Socket.IO events pushed to the browser."""

from flask import current_app
from flask_socketio import emit

from button_pi.extensions import socketio

COUNTERS_EVENT = "counters"


def counters_payload() -> dict[str, int]:
    """Serialize the current counts, keyed by pin number as a string."""
    counter = current_app.extensions["press_counter"]
    return {str(channel): count for channel, count in counter.snapshot().items()}


def broadcast_counters() -> None:
    """Send the current counts to every connected client."""
    socketio.emit(COUNTERS_EVENT, counters_payload())


@socketio.on("connect")
def on_connect() -> None:
    """Send the current state to a client as soon as it connects."""
    emit(COUNTERS_EVENT, counters_payload())
