from src.main import run_notification_hub


def test_notification_hub():
    assert run_notification_hub(1)['service'] == 'notification-hub'
