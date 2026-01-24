from src.cache import warm


def test_warm():
    assert warm([1, 2]) == [1, 2]
