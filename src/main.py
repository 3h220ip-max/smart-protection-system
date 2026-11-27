"""Demo entry point for the Smart Protection & Automation System prototype.

Run from the project root:

    python3 src/main.py

It creates the SQLite database, inserts one sample site, device, sensor and
event, then prints what was stored. Sample data only -- nothing real.
"""

import os
import sys

# Allow running as `python3 src/main.py` from the project root:
# make sure this file's own folder is on the import path.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from database import create_database, insert_device, insert_event, insert_sensor, insert_site
from models import Device, Event, Sensor

DB_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                       "protection.db")


def main() -> None:
    conn = create_database(DB_PATH)

    # One sample site.
    site_id = insert_site(
        conn,
        name="Sample Retail Shop",
        location="Nasr City, Cairo",
        site_type="retail",
    )

    # One sample camera at that site.
    camera = Device(
        name="Entrance Camera",
        device_type="camera",
        site_id=site_id,
        status="online",
        installed_on="2026-01-15",
    )
    insert_device(conn, camera)

    # One sample motion sensor near the entrance.
    motion = Sensor(
        sensor_type="motion",
        site_id=site_id,
        device_id=camera.device_id,
        location_note="Above the main entrance",
    )
    insert_sensor(conn, motion)

    # One sample event reported by that sensor.
    event = Event(
        event_type="motion_detected",
        description="Motion detected at the main entrance after closing time.",
        occurred_at="2026-11-26T21:30:00",
        device_id=camera.device_id,
        sensor_id=motion.sensor_id,
        severity="medium",
    )
    insert_event(conn, event)

    print("Database created:", DB_PATH)
    print(f"Site   : id={site_id}")
    print(f"Device : id={camera.device_id}  {camera.name} ({camera.device_type})"
          f"  status={camera.status}")
    print(f"Sensor : id={motion.sensor_id}  {motion.sensor_type}"
          f"  @ {motion.location_note}")
    print(f"Event  : id={event.event_id}  {event.event_type}"
          f"  severity={event.severity}  at {event.occurred_at}")
    print("Demo finished OK.")

    conn.close()


if __name__ == "__main__":
    main()
