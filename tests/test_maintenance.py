import pytest
from app.maintenance import maintenance_status


def test_status_ok():
    assert maintenance_status(300, 250, 250)["status"] == "ok"


def test_status_due_soon():
    result = maintenance_status(485, 250, 250)
    assert result["status"] == "due_soon"
    assert result["remaining_hours"] == 15


def test_status_overdue():
    assert maintenance_status(510, 250, 250)["status"] == "overdue"


def test_invalid_interval():
    with pytest.raises(ValueError):
        maintenance_status(100, 0, 0)


def test_service_reading_cannot_exceed_current_hours():
    with pytest.raises(ValueError):
        maintenance_status(100, 150, 250)
