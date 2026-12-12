"""Thread-safe press counters, one per button channel."""

from __future__ import annotations

import threading
from collections.abc import Iterable


class UnknownChannelError(KeyError):
    """Raised when a channel that is not being tracked is requested."""


class PressCounter:
    """Keep a press count for each configured channel.

    GPIO callbacks run on a thread owned by ``RPi.GPIO`` while HTTP requests
    run on the web server threads, so every access is guarded by a lock.
    """

    def __init__(self, channels: Iterable[int]) -> None:
        self._counts: dict[int, int] = dict.fromkeys(channels, 0)
        self._lock = threading.Lock()

    @property
    def channels(self) -> tuple[int, ...]:
        return tuple(self._counts)

    def increment(self, channel: int) -> int:
        """Add one press to ``channel`` and return the new count."""
        return self._add(channel, 1)

    def decrement(self, channel: int) -> int:
        """Remove one press from ``channel`` (never below zero) and return the new count."""
        return self._add(channel, -1)

    def reset(self) -> None:
        """Set every counter back to zero."""
        with self._lock:
            for channel in self._counts:
                self._counts[channel] = 0

    def snapshot(self) -> dict[int, int]:
        """Return a copy of the current counts."""
        with self._lock:
            return dict(self._counts)

    def _add(self, channel: int, delta: int) -> int:
        with self._lock:
            if channel not in self._counts:
                raise UnknownChannelError(channel)
            self._counts[channel] = max(0, self._counts[channel] + delta)
            return self._counts[channel]
