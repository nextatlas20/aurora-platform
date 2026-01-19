from src.main import run_ledger_export


def test_ledger_export():
    assert run_ledger_export(1)['service'] == 'ledger-export'
