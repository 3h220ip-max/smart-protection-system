![Smart Protection & Automation System](assets/cover.png)

# Smart Protection & Automation System — Prototype

A prototype system that combines real-world protection-system installation
experience with core computer-science studies: database design, object-oriented
programming, systems analysis, signals, and logic design.

> **Honest note:** This is an academic / personal prototype in active
> development. It is a learning project, not a deployed product. It has not been
> used in production, and no performance results or metrics are claimed.

## About the Author

**Hassan Hessien** — second-year Artificial Intelligence undergraduate at the
Egyptian Russian University (ERU), Cairo, Egypt.

Before and alongside university, I worked in the field coordinating and
supporting the installation of surveillance and protection systems at
industrial and retail sites (as a Field Coordinator & Client Liaison). This
project is where that field experience meets my studies: it models the sites,
devices, sensors, events, and alerts of a protection system as a designed
software system.

## What It Is

A small, well-structured Python application that:

- Models a protection/automation installation: **sites** (factories, shops,
  warehouses), **devices** (cameras and control units), and **sensors**
  (motion, door, smoke, …).
- Records **events** reported by devices and sensors (motion detected, door
  opened, device offline, …).
- Raises **alerts** from events according to simple, explicit rules.
- Stores everything in a **SQLite database** designed from an entity
  relationship model (see `docs/design.md`).
- Keeps a **maintenance log** for installations, checks, and repairs — the
  part of the job that happens on site, in the real world.

Two parts are intentionally left as documented stubs for future work:

- **Signal / anomaly logic** (`src/signals_stub.py`) — where sensor readings
  will later be analysed for unusual patterns, applying Signals & Systems
  concepts from my coursework.
- **LLM alert summaries** (`src/llm_hook_stub.py`) — where an event history
  will later be summarised into a short, human-readable alert brief.

## Features

- [x] SQLite schema generated from the ERD (users, sites, devices, sensors,
      events, alerts, maintenance logs)
- [x] Object-oriented domain models (dataclasses) for devices, sensors,
      events, and alerts
- [x] Demo entry point that initialises the database and inserts sample data
- [ ] Rule-based alert engine (in progress)
- [ ] Signal-processing / anomaly-detection module (stub)
- [ ] LLM-generated alert summaries (stub)
- [ ] Simple reporting view (events per site, open alerts)

## Architecture Overview

```
            +----------------------+
 Sites ---> |  Devices / Sensors   | ---> Events ---> Alerts
            +----------------------+        |
                                            v
   Users (admins / operators)        Maintenance Logs
                                            |
                                     SQLite Database
```

- **`src/models.py`** — domain classes (the "things" in the system).
- **`src/database.py`** — creates the SQLite schema that matches the ERD and
  provides small insert helpers.
- **`src/main.py`** — demo entry point: builds the database, inserts one
  sample site/device/sensor/event, and prints what was stored.
- **`src/signals_stub.py`** — placeholder for future signal/anomaly logic.
- **`src/llm_hook_stub.py`** — placeholder for a future LLM integration.

Full design notes: [`docs/design.md`](docs/design.md).

## Tech Stack

- **Python 3** (standard library only — no external packages required)
- **SQLite** via the built-in `sqlite3` module
- **OOP design** with `dataclasses`
- Design documented with a text ERD, module breakdown, and data-flow notes

## How to Run

```bash
# From the project root:
python3 src/main.py
```

This creates `protection.db` in the project root, inserts sample data, and
prints the stored device and event. Delete `protection.db` at any time — it is
recreated on the next run.

Check that everything compiles:

```bash
python3 -m py_compile src/*.py
```

## Project Structure

```
smart-protection-system/
├── README.md
├── requirements.txt        # stdlib only — nothing to install
├── .gitignore
├── docs/
│   └── design.md           # problem, scope, ERD, modules, data flow
└── src/
    ├── models.py           # domain dataclasses
    ├── database.py         # SQLite schema + insert helpers
    ├── main.py             # demo entry point
    ├── signals_stub.py     # TODO: signal / anomaly logic
    └── llm_hook_stub.py    # TODO: LLM alert summaries
```

## Roadmap

1. **Now** — data model, schema, and demo seed data (this scaffold).
2. **Next** — rule-based alert engine (e.g. repeated motion events at night →
   high-priority alert).
3. **Then** — sensor-reading simulation and a first anomaly check in
   `signals_stub.py`.
4. **Later** — optional LLM hook that summarises a site's recent alerts into
   one short brief.
5. **Ongoing** — tests, a small CLI for queries, and clearer reports.

## What This Project Demonstrates

- Systems analysis: turning a real field workflow into entities, relations,
  and modules.
- Database design: a normalised SQLite schema with foreign keys.
- OOP in Python: small, single-responsibility classes.
- Honest engineering: stubs are labelled as stubs, and unfinished parts are
  described as plans, not achievements.
