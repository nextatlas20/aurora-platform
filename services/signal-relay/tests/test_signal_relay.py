from src.main import run_signal_relay


def test_signal_relay():
    assert run_signal_relay(1)['service'] == 'signal-relay'
