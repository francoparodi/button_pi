import threading

import pytest

from button_pi.counter import PressCounter, UnknownChannelError


def test_starts_at_zero():
    assert PressCounter([10, 18]).snapshot() == {10: 0, 18: 0}


def test_increment_and_decrement():
    counter = PressCounter([10])
    assert counter.increment(10) == 1
    assert counter.increment(10) == 2
    assert counter.decrement(10) == 1


def test_decrement_never_goes_below_zero():
    counter = PressCounter([10])
    assert counter.decrement(10) == 0


def test_reset_clears_every_channel():
    counter = PressCounter([10, 18])
    counter.increment(10)
    counter.increment(18)
    counter.reset()
    assert counter.snapshot() == {10: 0, 18: 0}


def test_unknown_channel_raises():
    with pytest.raises(UnknownChannelError):
        PressCounter([10]).increment(99)


def test_snapshot_is_a_copy():
    counter = PressCounter([10])
    counter.snapshot()[10] = 42
    assert counter.snapshot() == {10: 0}


def test_concurrent_increments_are_not_lost():
    counter = PressCounter([10])

    def press_many():
        for _ in range(1000):
            counter.increment(10)

    threads = [threading.Thread(target=press_many) for _ in range(8)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()

    assert counter.snapshot() == {10: 8000}
