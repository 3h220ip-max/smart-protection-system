# SAM 3 Cairo Street Demo

![Cairo Traffic Detection — SAM 3 demo cover](traffic-cover.jpg)

`sam3-cairo-street-demo.ipynb` — a Google Colab notebook that adds a vision ML layer to the Smart Protection & Automation System using Meta's **SAM 3** (open source: https://github.com/facebookresearch/sam3).

## What it does
- Segments a street photo by **text prompt** — `white microbus`, `auto rickshaw` (tuk-tuk), `motorcycle`, `car`, `truck`, `person` — classes fixed-list detectors like YOLO handle poorly on Egyptian streets.
- Draws masks/boxes, counts each class, and writes the counts as events into a **SQLite** log (`detection_events` table).
- Optional extension: tracks the same concepts through a short video clip.

## Run it
1. Open the notebook in Google Colab; set the runtime to **GPU**.
2. Get a free Hugging Face account and request access to the checkpoints at https://huggingface.co/facebook/sam3 (approval needed before the model downloads).
3. Run the cells in order; upload your own Cairo street photo when asked.

## Notes
- Prompts are English phrases; synonyms matter (`minibus`, `white van`, `three wheeled motorcycle taxi`). Log what works.
- SAM 3 is under the SAM License (free for research/commercial use; no military use).
- Inspired by Dairus Okoh's Lagos traffic demo (LinkedIn, Nov 2026).

## Counting layer (Part 2 — Roboflow Supervision)
The notebook's second part converts SAM 3's raw masks into standard `supervision` Detections and adds:
- Per-class counts with a labelled annotated image (`sam3_supervision_annotated.png`).
- A **PolygonZone** road-area count, logged into the same SQLite `detection_events` table (source tagged `[road-zone]`).
- An optional video pattern: **ByteTrack** stable IDs + a **LineZone** counter for unique vehicles crossing a line (1 fps sampling, short clips).
