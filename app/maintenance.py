def maintenance_status(engine_hours: float, last_service_hours: float,
                       interval_hours: float = 250,
                       due_soon_window: float = 25) -> dict:
    """Calculate a simple preventive-maintenance status from hour-meter readings."""
    if interval_hours <= 0:
        raise ValueError("interval_hours must be greater than zero")
    if engine_hours < 0 or last_service_hours < 0:
        raise ValueError("hour readings cannot be negative")
    if last_service_hours > engine_hours:
        raise ValueError("last_service_hours cannot exceed engine_hours")

    next_due = last_service_hours + interval_hours
    remaining = next_due - engine_hours
    if remaining <= 0:
        status = "overdue"
    elif remaining <= due_soon_window:
        status = "due_soon"
    else:
        status = "ok"

    return {
        "status": status,
        "next_due_hours": next_due,
        "remaining_hours": max(0, remaining),
    }
