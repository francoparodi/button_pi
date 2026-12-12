"""HTTP routes: the scoreboard page and the manual correction endpoints."""

from flask import Blueprint, abort, current_app, redirect, render_template, url_for

from button_pi.counter import UnknownChannelError
from button_pi.events import broadcast_counters

bp = Blueprint("views", __name__)


def _counter():
    return current_app.extensions["press_counter"]


@bp.get("/")
def index():
    return render_template("index.html", counts=_counter().snapshot())


@bp.post("/channels/<int:channel>/increment")
def increment(channel: int):
    try:
        _counter().increment(channel)
    except UnknownChannelError:
        abort(404)
    broadcast_counters()
    return redirect(url_for("views.index"))


@bp.post("/channels/<int:channel>/decrement")
def decrement(channel: int):
    try:
        _counter().decrement(channel)
    except UnknownChannelError:
        abort(404)
    broadcast_counters()
    return redirect(url_for("views.index"))


@bp.post("/reset")
def reset():
    _counter().reset()
    broadcast_counters()
    return redirect(url_for("views.index"))
