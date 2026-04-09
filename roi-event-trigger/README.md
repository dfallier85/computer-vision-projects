# ROI-Based Detection and Event Triggering

A practical GitHub-style guide for turning object detection into an event trigger using a region of interest (ROI).

This project builds on basic object detection and adds one of the most useful next steps:
- define a region
- detect when an object enters it
- trigger some action or log event

This is a strong foundation for:
- intrusion detection
- workstation monitoring
- part-present logic
- snapshot capture
- rule-based event systems

---

## What This Project Covers

- MediaPipe object detection with OpenCV
- rectangular ROI drawing
- center-point-in-ROI logic
- on-screen event triggering
- optional snapshot saving
- a clean starter script for event-based vision systems

---

## Why This Matters

Basic detection tells you what the camera sees.

ROI logic tells you when what the camera sees actually matters.

That is the step that starts turning a detection demo into a usable vision application.

---

## Folder Structure

```text
roi-event-trigger/
├── README.md
├── python/
│   └── roi_event_trigger.py
├── docs/
│   ├── roi_logic_notes.md
│   ├── event_trigger_notes.md
│   └── testing_workflow.md
├── templates/
│   └── roi_project_template.md
└── .gitignore
```

---

## Requirements

- Python 3
- OpenCV
- MediaPipe
- a supported `.tflite` detection model
- camera or stream source

Install dependencies:

```bash
pip3 install opencv-python mediapipe numpy
```

---

## Example Model

A common starter model is:
- `efficientdet_lite0.tflite`

Update the script with the correct local model path.

---

## Run

```bash
python3 python/roi_event_trigger.py
```

Press `q` to quit.

---

## How to Use This Repo

Start with:
- `docs/roi_logic_notes.md`
- `docs/event_trigger_notes.md`
- `docs/testing_workflow.md`

Then run:
- `python/roi_event_trigger.py`

Use:
- `templates/roi_project_template.md`

for future ROI-based CV writeups.

---

## Author Notes

This repo is intentionally simple and readable. It is meant to be the clean next layer after basic object detection.
