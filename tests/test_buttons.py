from button_pi import gpio_stub
from button_pi.buttons import ButtonMonitor
from button_pi.counter import PressCounter


def test_start_configures_pins_once():
    gpio_stub.cleanup()
    calls = []
    monitor = ButtonMonitor(PressCounter([10, 18]), lambda: calls.append(1))

    monitor.start()
    monitor.start()

    assert monitor.started
    assert gpio_stub.getmode() == gpio_stub.BOARD
    assert set(gpio_stub._callbacks) == {10, 18}

    gpio_stub.simulate_edge(18)
    assert calls == [1]


def test_stop_releases_pins():
    gpio_stub.cleanup()
    monitor = ButtonMonitor(PressCounter([10]), lambda: None)
    monitor.start()
    monitor.stop()

    assert not monitor.started
    assert gpio_stub._callbacks == {}
    monitor.stop()  # stopping twice is harmless
