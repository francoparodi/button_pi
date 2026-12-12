"""Wire the physical push buttons to the press counter."""

from __future__ import annotations

import logging
from collections.abc import Callable

from button_pi.counter import PressCounter
from button_pi.hardware import GPIO

logger = logging.getLogger(__name__)


class ButtonMonitor:
    """Count rising edges on the button pins and notify a listener.

    Each button is wired between 3V3 and its pin, with the internal pull-down
    enabled, so a press produces a rising edge.
    """

    def __init__(
        self,
        counter: PressCounter,
        on_change: Callable[[], None],
        bounce_ms: int = 300,
    ) -> None:
        self._counter = counter
        self._on_change = on_change
        self._bounce_ms = bounce_ms
        self._started = False

    @property
    def started(self) -> bool:
        return self._started

    def start(self) -> None:
        """Configure the pins and register the edge callbacks (idempotent)."""
        if self._started:
            return
        GPIO.setwarnings(False)
        GPIO.setmode(GPIO.BOARD)
        for channel in self._counter.channels:
            GPIO.setup(channel, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)
            GPIO.add_event_detect(
                channel, GPIO.RISING, callback=self._handle_press, bouncetime=self._bounce_ms
            )
        self._started = True
        logger.info("Listening for button presses on pins %s", self._counter.channels)

    def stop(self) -> None:
        """Release the GPIO pins."""
        if not self._started:
            return
        GPIO.cleanup()
        self._started = False

    def _handle_press(self, channel: int) -> None:
        # Runs on the RPi.GPIO event thread.
        count = self._counter.increment(channel)
        logger.debug("Press on pin %s, count is now %s", channel, count)
        self._on_change()
