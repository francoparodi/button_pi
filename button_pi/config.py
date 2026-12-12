"""Application configuration, overridable through environment variables."""

import os
import secrets


class Config:
    """Default configuration used when running the application."""

    # A random key is fine for a single-process LAN demo; set SECRET_KEY to
    # keep sessions valid across restarts.
    SECRET_KEY = os.environ.get("SECRET_KEY", secrets.token_hex(32))

    # Physical (BOARD) pin numbers the two push buttons are wired to.
    BUTTON_PINS = (10, 18)

    # Minimum time between two accepted presses of the same button.
    BUTTON_BOUNCE_MS = int(os.environ.get("BUTTON_BOUNCE_MS", "300"))

    # Disable to run the web UI without touching the GPIO header.
    GPIO_ENABLED = os.environ.get("GPIO_ENABLED", "1") == "1"


class TestConfig(Config):
    """Configuration used by the test suite."""

    TESTING = True
    SECRET_KEY = "test"
