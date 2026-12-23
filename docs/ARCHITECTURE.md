# Architecture

## Prototype data flow

```text
GPS / hour-meter device (future)
             |
     Secure ingestion API (future)
             |
    Validation and normalization
             |
   Database storage (future)
             |
 Maintenance rules and analytics
             |
      FastAPI REST API
             |
       Web dashboard
```

## Current implementation

- `app/main.py`: FastAPI endpoints and synthetic demonstration data.
- `app/maintenance.py`: hour-based maintenance calculation.
- `app/static/index.html`: browser dashboard.
- `tests/`: unit tests.

## Production considerations

Use TLS, device authentication, role-based authorization, input validation, audit logs, secure secret management, and retention controls. Handle missing, delayed, duplicated, and implausible telemetry. Use manufacturer-approved maintenance schedules. Protect machine-location data.
