"""Domain models for the Smart Protection & Automation System prototype.

These dataclasses represent the core "things" in the system. They hold data
only -- all database work lives in database.py.

Entities here mirror the ERD in docs/design.md.
"""

from dataclasses import dataclass
from typing import Optional


@dataclass
class Device:
    """A piece of installed hardware at a site (camera, DVR, control unit)."""

    name: str
    device_type: str  # e.g. "camera", "dvr", "control_unit"
    site_id: int  # FK -> Sites.site_id
    status: str = "online"  # online / offline / maintenance
    installed_on: Optional[str] = None  # ISO date, e.g. "2026-01-15"
    device_id: Optional[int] = None  # filled in after DB insert


@dataclass
class Sensor:
    """A sensor installed at a site, optionally attached to a device."""

    sensor_type: str  # e.g. "motion", "door", "smoke", "temperature"
    site_id: int  # FK -> Sites.site_id
    device_id: Optional[int] = None  # FK -> Devices.device_id (if attached)
    location_note: str = ""  # where exactly it is placed
    status: str = "active"  # active / inactive
    sensor_id: Optional[int] = None  # filled in after DB insert


@dataclass
class Event:
    """Something a device or sensor reported at a point in time."""

    event_type: str  # e.g. "motion_detected", "door_opened", "device_offline"
    description: str
    occurred_at: str  # ISO timestamp, e.g. "2026-11-26T21:30:00"
    device_id: Optional[int] = None  # FK -> Devices.device_id
    sensor_id: Optional[int] = None  # FK -> Sensors.sensor_id
    severity: str = "low"  # low / medium / high
    event_id: Optional[int] = None  # filled in after DB insert


@dataclass
class Alert:
    """A notification-worthy conclusion drawn from an event."""

    event_id: int  # FK -> Events.event_id (the triggering event)
    alert_level: str  # info / warning / critical
    message: str
    created_at: str  # ISO timestamp
    status: str = "open"  # open / acknowledged / resolved
    alert_id: Optional[int] = None  # filled in after DB insert
