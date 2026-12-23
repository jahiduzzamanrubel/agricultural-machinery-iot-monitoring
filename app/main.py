from datetime import datetime, timezone
from pathlib import Path
from typing import Optional

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from app.maintenance import maintenance_status

BASE_DIR = Path(__file__).resolve().parent
app = FastAPI(title="Agricultural Machinery IoT Monitoring API",
              description="Prototype API using synthetic fleet data.",
              version="0.1.0")

MACHINES = [
    {"machine_id": "DEMO-HRV-001", "machine_type": "Combine harvester",
     "model": "Harvester Demo A", "status": "online", "latitude": 25.7461,
     "longitude": 89.2508, "engine_hours": 487, "last_service_hours": 250,
     "service_interval_hours": 250, "last_reported": "2026-12-22T09:30:00+06:00"},
    {"machine_id": "DEMO-HRV-002", "machine_type": "Combine harvester",
     "model": "Harvester Demo B", "status": "offline", "latitude": 24.3745,
     "longitude": 88.6042, "engine_hours": 721, "last_service_hours": 500,
     "service_interval_hours": 250, "last_reported": "2026-12-21T17:10:00+06:00"},
    {"machine_id": "DEMO-TRC-003", "machine_type": "Tractor",
     "model": "Tractor Demo C", "status": "online", "latitude": 23.8103,
     "longitude": 90.4125, "engine_hours": 163, "last_service_hours": 0,
     "service_interval_hours": 250, "last_reported": "2026-12-22T10:05:00+06:00"},
]

SERVICE_EVENTS = [
    {"event_id": "EVT-1001", "machine_id": "DEMO-HRV-001",
     "issue": "Routine inspection required", "severity": "medium",
     "status": "open", "reported_at": "2026-12-22T09:35:00+06:00"},
    {"event_id": "EVT-1002", "machine_id": "DEMO-HRV-002",
     "issue": "Telemetry signal not received", "severity": "low",
     "status": "investigating", "reported_at": "2026-12-22T08:15:00+06:00"},
]


@app.get("/", include_in_schema=False)
def dashboard():
    return FileResponse(BASE_DIR / "static" / "index.html")


@app.get("/api/health")
def health():
    return {"status": "ok", "service": "agricultural-machinery-iot-monitoring",
            "timestamp": datetime.now(timezone.utc).isoformat()}


@app.get("/api/machines")
def list_machines():
    result = []
    for machine in MACHINES:
        item = machine.copy()
        item["maintenance"] = maintenance_status(
            item["engine_hours"], item["last_service_hours"],
            item["service_interval_hours"])
        result.append(item)
    return {"count": len(result), "machines": result}


@app.get("/api/machines/{machine_id}")
def get_machine(machine_id: str):
    for machine in MACHINES:
        if machine["machine_id"] == machine_id:
            item = machine.copy()
            item["maintenance"] = maintenance_status(
                item["engine_hours"], item["last_service_hours"],
                item["service_interval_hours"])
            return item
    raise HTTPException(status_code=404, detail="Machine not found")


@app.get("/api/service-events")
def list_service_events(status: Optional[str] = None):
    events = SERVICE_EVENTS
    if status:
        events = [event for event in events if event["status"] == status]
    return {"count": len(events), "events": events}


app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")
