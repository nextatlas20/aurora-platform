from src.main import run_audit_bridge


def test_audit_bridge():
    assert run_audit_bridge(1)['service'] == 'audit-bridge'
