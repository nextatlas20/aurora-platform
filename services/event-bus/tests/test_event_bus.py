from src.main import dispatch


def test_dispatch():
    assert dispatch('build')['dispatched'] is True
