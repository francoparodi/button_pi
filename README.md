# Button Pi

[![CI](https://github.com/francoparodi/button_pi/actions/workflows/ci.yml/badge.svg)](https://github.com/francoparodi/button_pi/actions/workflows/ci.yml)
[![Python](https://img.shields.io/badge/python-3.10%20%7C%203.11%20%7C%203.12%20%7C%203.13-blue)](pyproject.toml)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)

A small Flask application that counts presses of two push buttons wired to a
Raspberry Pi and pushes the counters to every connected browser in real time
over Socket.IO. Counters can also be corrected or reset from the web page, and
every client sees the change immediately.

## How it works

```
 push button ──► RPi.GPIO edge callback ──► PressCounter ──► Socket.IO broadcast ──► browsers
                                                ▲
 browser (POST /channels/<pin>/increment) ──────┘
```

- **`button_pi/buttons.py`** – `ButtonMonitor` configures the pins with the
  internal pull-down resistor and registers a debounced rising-edge callback.
- **`button_pi/counter.py`** – `PressCounter` holds the counts. The GPIO
  callback runs on a thread owned by `RPi.GPIO`, so all access is guarded by a
  lock.
- **`button_pi/events.py`** – Socket.IO handlers: the current state is sent on
  connect and broadcast after every change.
- **`button_pi/views.py`** – the scoreboard page and the `POST` endpoints used
  to correct the counters.
- **`button_pi/hardware.py`** – imports `RPi.GPIO` when available and falls back
  to an in-memory stub (`gpio_stub.py`) otherwise, so the app runs and is tested
  on any machine.

## Hardware

Two momentary push buttons, each connected between 3V3 and a GPIO pin:

| Button | Physical pin (BOARD) |
| ------ | -------------------- |
| Left   | 10                   |
| Right  | 18                   |

![Wiring diagram](docs/button_pi_bb.png)

The Fritzing source is in [`docs/button_pi.fzz`](docs/button_pi.fzz).

## Getting started

Requires Python 3.10 or later.

```sh
git clone https://github.com/francoparodi/button_pi.git
cd button_pi
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[pi]"      # on the Raspberry Pi
# pip install -e ".[dev]"   # on a development machine (no GPIO needed)
```

### Run (development)

```sh
python wsgi.py
```

Then open <http://raspberrypi.local:5000>.

### Run (production)

Flask-SocketIO needs a single worker; the threaded worker handles WebSocket
connections through `simple-websocket`:

```sh
SECRET_KEY=change-me gunicorn -k gthread --threads 50 -w 1 -b 0.0.0.0:8080 wsgi:app
```

### Configuration

| Variable           | Default  | Description                                   |
| ------------------ | -------- | --------------------------------------------- |
| `SECRET_KEY`       | random   | Flask secret key.                             |
| `BUTTON_BOUNCE_MS` | `300`    | Debounce time applied to each button.         |
| `GPIO_ENABLED`     | `1`      | Set to `0` to run the web UI without GPIO.    |

## Development

```sh
pip install -e ".[dev]"
pre-commit install          # run Ruff and the other hooks on every commit
pytest --cov                # run the test suite with coverage
```

On a machine without `RPi.GPIO` the stub is used automatically; tests use
`gpio_stub.simulate_edge(pin)` to emulate a button press.

## Project layout

```
button_pi/
├── __init__.py      # application factory
├── buttons.py       # GPIO wiring
├── config.py        # configuration
├── counter.py       # thread-safe counters
├── events.py        # Socket.IO handlers
├── extensions.py    # Flask extensions
├── gpio_stub.py     # RPi.GPIO stand-in
├── hardware.py      # real/stub GPIO selection
├── views.py         # HTTP routes
├── static/
└── templates/
tests/               # pytest suite
```

## License

Released under the [MIT License](LICENSE).
