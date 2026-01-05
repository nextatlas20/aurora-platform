from src.main import verify_identity


def test_verify_identity():
    assert verify_identity('user-1')
