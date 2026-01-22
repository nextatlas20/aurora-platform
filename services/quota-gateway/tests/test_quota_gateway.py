from src.main import run_quota_gateway


def test_quota_gateway():
    assert run_quota_gateway(1)['service'] == 'quota-gateway'
