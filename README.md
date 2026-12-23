# Agricultural Machinery IoT Monitoring

A practical prototype for monitoring agricultural machinery fleets through GPS position, engine-hour readings, preventive-maintenance rules, and service-event tracking.

> **Prototype notice:** All machine identifiers, coordinates, hour-meter readings, and service events in this repository are synthetic demonstration data. This project is not connected to any company system or live machine.

## The problem

Agricultural machinery owners and service teams need timely visibility into machine location, operating hours, upcoming maintenance, and unresolved service issues. This project demonstrates a simple digital workflow that brings these signals together.

## Current features

- Fleet overview and machine status dashboard
- Sample GPS coordinates and last-reported timestamps
- Preventive-maintenance alerts based on configurable engine-hour intervals
- Service-event API
- FastAPI backend and browser dashboard
- Unit tests for maintenance calculations

## Run locally

Requires Python 3.10 or later.

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000 for the dashboard and http://127.0.0.1:8000/docs for API documentation.

Run tests with `pytest`.

## API endpoints

| Endpoint | Description |
|---|---|
| `GET /api/health` | Health check |
| `GET /api/machines` | Fleet data with maintenance status |
| `GET /api/machines/{machine_id}` | Details for one machine |
| `GET /api/service-events` | Service events; optional status filter |

## Maintenance rule

The demonstration uses a 250-hour interval by default. A machine is marked overdue when current engine hours reach or exceed the next due reading, due soon when it is within 25 hours, and OK otherwise. Real deployments must use manufacturer-approved maintenance schedules and applicable warranty policies.

## Roadmap

1. Add authenticated telemetry ingestion over HTTPS or MQTT.
2. Persist readings and service history in PostgreSQL.
3. Add role-based access for owners, dealers, and service teams.
4. Add map views, geofencing, and offline field workflows.
5. Analyze utilization, downtime, maintenance compliance, and first-time-fix rate.

## Privacy and security

Never commit real customer information, exact machine locations, company-confidential data, API keys, passwords, or device credentials. A production deployment should use TLS, authentication, authorization, audit logs, input validation, and a documented data-retention policy.

## Contributing

Issues and pull requests are welcome. Include tests for changes to maintenance calculations.

## License

MIT. See [LICENSE](LICENSE).
