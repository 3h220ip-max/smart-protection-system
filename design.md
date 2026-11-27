# System Design — Smart Protection & Automation System (Prototype)

## 1. Problem Statement

Small and medium sites (shops, warehouses, small factories) often have
surveillance cameras and protection sensors installed, but the information
they produce is scattered: events live in separate device apps, maintenance
visits are remembered informally, and nobody has one clear view of *what
happened, where, and whether anyone responded*.

This prototype explores a simple question from my field experience installing
such systems:

> Can the core of a protection system — sites, devices, sensors, events,
> alerts, and maintenance — be modelled as one clean, well-designed software
> system that a student can build, explain, and extend?

## 2. Scope

**In scope (prototype):**

- Register sites, devices, and sensors.
- Record events reported by devices/sensors.
- Derive alerts from events using simple, explicit rules.
- Log maintenance work against devices.
- Persist everything in SQLite.

**Out of scope (for now):**

- Real camera/video streaming or image processing.
- Connecting to physical hardware.
- User authentication and a web/mobile UI.
- Any production or commercial use — this is an academic prototype.

## 3. Main Entities (ERD in Text)

### Users
People who operate the system.

| Field        | Type    | Notes                          |
|--------------|---------|--------------------------------|
| user_id      | INTEGER | Primary key                    |
| name         | TEXT    | Full name                      |
| role         | TEXT    | `admin` or `operator`          |
| email        | TEXT    | Optional contact               |

### Sites
A protected location (factory, shop, warehouse, office).

| Field        | Type    | Notes                          |
|--------------|---------|--------------------------------|
| site_id      | INTEGER | Primary key                    |
| name         | TEXT    | e.g. "Retail Shop — Nasr City" |
| location     | TEXT    | Address / area                 |
| site_type    | TEXT    | factory / retail / warehouse / office |
| owner_user_id| INTEGER | FK → Users.user_id (site contact/owner) |

### Devices
Installed hardware at a site (cameras, recorders, control units).

| Field        | Type    | Notes                          |
|--------------|---------|--------------------------------|
| device_id    | INTEGER | Primary key                    |
| site_id      | INTEGER | FK → Sites.site_id             |
| name         | TEXT    | e.g. "Entrance Camera"         |
| device_type  | TEXT    | camera / dvr / control_unit    |
| status       | TEXT    | online / offline / maintenance |
| installed_on | TEXT    | Date (ISO format)              |

### Sensors
Sensors attached to a device or installed at a site.

| Field        | Type    | Notes                          |
|--------------|---------|--------------------------------|
| sensor_id    | INTEGER | Primary key                    |
| device_id    | INTEGER | FK → Devices.device_id (nullable if standalone) |
| site_id      | INTEGER | FK → Sites.site_id             |
| sensor_type  | TEXT    | motion / door / smoke / temperature |
| location_note| TEXT    | Where exactly it is placed     |
| status       | TEXT    | active / inactive              |

### Events
Something a device or sensor reported at a point in time.

| Field        | Type    | Notes                          |
|--------------|---------|--------------------------------|
| event_id     | INTEGER | Primary key                    |
| device_id    | INTEGER | FK → Devices.device_id (nullable) |
| sensor_id    | INTEGER | FK → Sensors.sensor_id (nullable) |
| event_type   | TEXT    | motion_detected / door_opened / device_offline / smoke_detected |
| description  | TEXT    | Short human-readable detail    |
| occurred_at  | TEXT    | Timestamp (ISO format)         |
| severity     | TEXT    | low / medium / high            |

### Alerts
A notification-worthy conclusion drawn from one or more events.

| Field        | Type    | Notes                          |
|--------------|---------|--------------------------------|
| alert_id     | INTEGER | Primary key                    |
| event_id     | INTEGER | FK → Events.event_id (triggering event) |
| alert_level  | TEXT    | info / warning / critical      |
| message      | TEXT    | What the operator should know  |
| status       | TEXT    | open / acknowledged / resolved |
| created_at   | TEXT    | Timestamp (ISO format)         |

### MaintenanceLogs
Work done on a device: installation, inspection, repair.

| Field        | Type    | Notes                          |
|--------------|---------|--------------------------------|
| log_id       | INTEGER | Primary key                    |
| device_id    | INTEGER | FK → Devices.device_id         |
| technician   | TEXT    | Who did the work               |
| action       | TEXT    | installed / inspected / repaired / replaced |
| notes        | TEXT    | What was done / found          |
| logged_at    | TEXT    | Timestamp (ISO format)         |

### Relations (summary)

- One **User** can be the contact for many **Sites** (1 → N).
- One **Site** has many **Devices** and many **Sensors** (1 → N).
- One **Device** can have many **Sensors**, many **Events**, and many
  **MaintenanceLogs** (1 → N).
- One **Sensor** can report many **Events** (1 → N).
- One **Event** can trigger at most one **Alert** in the current design
  (1 → 0..1); a future rule engine may group several events into one alert.

## 4. Module Breakdown

| Module              | Responsibility                                                                 |
|---------------------|---------------------------------------------------------------------------------|
| `src/models.py`     | Domain dataclasses: Device, Sensor, Event, Alert (plain data, no DB code).      |
| `src/database.py`   | Creates the SQLite schema matching this ERD; small typed insert helpers.       |
| `src/main.py`       | Demo entry point: initialise DB, insert sample site/device/sensor/event, print result. |
| `src/signals_stub.py` | **Stub.** Future home of sensor-signal / anomaly logic (Signals coursework).  |
| `src/llm_hook_stub.py` | **Stub.** Future home of LLM-generated alert summaries.                      |

Design rule: models know nothing about the database; the database module
knows nothing about business rules; future rule/signal/LLM logic will read
events through the database module rather than touching tables directly.

## 5. Data Flow (Simple)

```
 [Camera / Sensor]
        │  reports something happened
        ▼
     Event  ──stored──▶  SQLite (events table)
        │
        ▼
  Alert rules (planned) ──▶  Alert ──stored──▶ SQLite (alerts table)
        │
        ▼
  Operator views open alerts ──▶ acknowledges / resolves
        │
        ▼
  Maintenance visit (if needed) ──▶ MaintenanceLog ──stored──▶ SQLite
```

1. A device or sensor reports an occurrence → an **Event** row is created.
2. (Planned) Rules inspect new events and may create an **Alert**.
3. An operator acknowledges and later resolves the alert.
4. If hardware work is needed, a **MaintenanceLog** entry is added against
   the device, closing the loop between the software record and the physical
   installation.

## 6. Future Extensions

- Simulate sensor readings and detect simple anomalies (e.g. repeated
  triggers in a short window) in `signals_stub.py`.
- Summarise a site's open alerts into one short brief via `llm_hook_stub.py`.
- Add a small command-line query tool (events per site, open alerts).
- Add unit tests for the schema helpers and alert rules.
