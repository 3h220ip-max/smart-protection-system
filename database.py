"""SQLite database setup for the Smart Protection & Automation System.

The schema below matches the ERD described in docs/design.md:
Users, Sites, Devices, Sensors, Events, Alerts, MaintenanceLogs.

Only the Python standard library is used (sqlite3).
"""

import sqlite3

from models import Alert, Device, Event, Sensor

SCHEMA = """
CREATE TABLE IF NOT EXISTS users (
    user_id INTEGER PRIMARY KEY,
    name    TEXT NOT NULL,
    role    TEXT NOT NULL DEFAULT 'operator',
    email   TEXT
);

CREATE TABLE IF NOT EXISTS sites (
    site_id       INTEGER PRIMARY KEY,
    name          TEXT NOT NULL,
    location      TEXT,
    site_type     TEXT,
    owner_user_id INTEGER REFERENCES users(user_id)
);

CREATE TABLE IF NOT EXISTS devices (
    device_id    INTEGER PRIMARY KEY,
    site_id      INTEGER NOT NULL REFERENCES sites(site_id),
    name         TEXT NOT NULL,
    device_type  TEXT NOT NULL,
    status       TEXT NOT NULL DEFAULT 'online',
    installed_on TEXT
);

CREATE TABLE IF NOT EXISTS sensors (
    sensor_id     INTEGER PRIMARY KEY,
    device_id     INTEGER REFERENCES devices(device_id),
    site_id       INTEGER NOT NULL REFERENCES sites(site_id),
    sensor_type   TEXT NOT NULL,
    location_note TEXT,
    status        TEXT NOT NULL DEFAULT 'active'
);

CREATE TABLE IF NOT EXISTS events (
    event_id    INTEGER PRIMARY KEY,
    device_id   INTEGER REFERENCES devices(device_id),
    sensor_id   INTEGER REFERENCES sensors(sensor_id),
    event_type  TEXT NOT NULL,
    description TEXT,
    occurred_at TEXT NOT NULL,
    severity    TEXT NOT NULL DEFAULT 'low'
);

CREATE TABLE IF NOT EXISTS alerts (
    alert_id    INTEGER PRIMARY KEY,
    event_id    INTEGER NOT NULL REFERENCES events(event_id),
    alert_level TEXT NOT NULL,
    message     TEXT,
    status      TEXT NOT NULL DEFAULT 'open',
    created_at  TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS maintenance_logs (
    log_id    INTEGER PRIMARY KEY,
    device_id INTEGER NOT NULL REFERENCES devices(device_id),
    technician TEXT,
    action     TEXT NOT NULL,
    notes      TEXT,
    logged_at  TEXT NOT NULL
);
"""


def create_database(db_path: str = "protection.db") -> sqlite3.Connection:
    """Create (or open) the SQLite database and make sure the schema exists."""
    conn = sqlite3.connect(db_path)
    conn.execute("PRAGMA foreign_keys = ON;")
    conn.executescript(SCHEMA)
    conn.commit()
    return conn


def insert_site(conn: sqlite3.Connection, name: str, location: str = "",
                site_type: str = "", owner_user_id=None) -> int:
    """Insert a site and return its new site_id."""
    cur = conn.execute(
        "INSERT INTO sites (name, location, site_type, owner_user_id)"
        " VALUES (?, ?, ?, ?)",
        (name, location, site_type, owner_user_id),
    )
    conn.commit()
    return cur.lastrowid


def insert_device(conn: sqlite3.Connection, device: Device) -> int:
    """Insert a Device model and return its new device_id."""
    cur = conn.execute(
        "INSERT INTO devices (site_id, name, device_type, status, installed_on)"
        " VALUES (?, ?, ?, ?, ?)",
        (device.site_id, device.name, device.device_type,
         device.status, device.installed_on),
    )
    conn.commit()
    device.device_id = cur.lastrowid
    return device.device_id


def insert_sensor(conn: sqlite3.Connection, sensor: Sensor) -> int:
    """Insert a Sensor model and return its new sensor_id."""
    cur = conn.execute(
        "INSERT INTO sensors (device_id, site_id, sensor_type, location_note, status)"
        " VALUES (?, ?, ?, ?, ?)",
        (sensor.device_id, sensor.site_id, sensor.sensor_type,
         sensor.location_note, sensor.status),
    )
    conn.commit()
    sensor.sensor_id = cur.lastrowid
    return sensor.sensor_id


def insert_event(conn: sqlite3.Connection, event: Event) -> int:
    """Insert an Event model and return its new event_id."""
    cur = conn.execute(
        "INSERT INTO events (device_id, sensor_id, event_type, description,"
        " occurred_at, severity) VALUES (?, ?, ?, ?, ?, ?)",
        (event.device_id, event.sensor_id, event.event_type,
         event.description, event.occurred_at, event.severity),
    )
    conn.commit()
    event.event_id = cur.lastrowid
    return event.event_id


def insert_alert(conn: sqlite3.Connection, alert: Alert) -> int:
    """Insert an Alert model and return its new alert_id."""
    cur = conn.execute(
        "INSERT INTO alerts (event_id, alert_level, message, status, created_at)"
        " VALUES (?, ?, ?, ?, ?)",
        (alert.event_id, alert.alert_level, alert.message,
         alert.status, alert.created_at),
    )
    conn.commit()
    alert.alert_id = cur.lastrowid
    return alert.alert_id
