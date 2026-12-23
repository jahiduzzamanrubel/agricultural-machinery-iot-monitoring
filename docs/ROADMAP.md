# Development roadmap

## Demonstration prototype
- [x] Synthetic fleet API
- [x] Engine-hour maintenance calculation
- [x] Browser dashboard
- [x] Unit tests

## Device connectivity
- [ ] Define a versioned telemetry schema
- [ ] Add authenticated device ingestion
- [ ] Add MQTT or HTTPS adapter
- [ ] Validate timestamps, coordinates, and hour-meter increments

## Operational workflows
- [ ] PostgreSQL persistence and service history
- [ ] Technician work orders
- [ ] Role-based access for owners, dealers, and service teams
- [ ] Alert escalation and notification preferences

## Analytics
- [ ] Utilization and downtime reporting
- [ ] Maintenance compliance
- [ ] Parts demand indicators
- [ ] First-time-fix and response-time metrics

## Pilot acceptance criteria
- Devices have unique identities and authenticated connections.
- Telemetry errors are logged and recoverable.
- Maintenance rules are approved by equipment experts.
- Location access is role-based and auditable.
- Pilot results are measured against a documented baseline.
