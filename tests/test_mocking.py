from datetime import datetime
from src import calculator

def test_get_current_hour_mocked(monkeypatch):
    class FakeDatetime:
        @staticmethod
        def now():
            return datetime(2026, 1, 1, 9, 0, 0)  # fixed time: 9 AM

    # Patch calculator.datetime to our fake
    monkeypatch.setattr(calculator, "datetime", FakeDatetime)

    assert calculator.get_current_hour() == 9