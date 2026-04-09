# Vehicle Counting from Camera Stream

A practical GitHub-style guide for counting vehicles from a live camera or stream using MediaPipe object detection and OpenCV.

This project builds on object detection and ROI logic by adding a running vehicle count. It is a strong mid-level computer vision portfolio piece because it shows:
- real-time detection
- class filtering
- spatial rules
- event counting
- annotated live output

---

## What This Project Covers

- opening a camera or stream
- running MediaPipe object detection
- filtering detections for vehicle classes
- drawing a counting ROI
- counting vehicles when their center enters the ROI
- displaying the running count
- a clean starter script for traffic-style CV pipelines

---

## Why This Matters

This is where a vision system starts acting more like a measurement tool instead of just a detector.

It turns:
- "I can detect objects"

into:

- "I can detect, filter, and count specific events from live video"

That is a much stronger portfolio signal.

---

## Folder Structure

```text
vehicle-counting-from-camera-stream/
├── README.md
├── python/
│   └── vehicle_counter.py
├── docs/
│   ├── counting_logic_notes.md
│   ├── roi_and_label_notes.md
│   └── testing_workflow.md
├── templates/
│   └── vehicle_counting_project_template.md
└── .gitignore
```

---

## Requirements

- Python 3
- OpenCV
- MediaPipe
- a supported `.tflite` detection model
- a live camera or stream source

Install dependencies:

```bash
pip3 install opencv-python mediapipe numpy
```

---

## Example Model

A common starter model is:
- `efficientdet_lite0.tflite`

Update the script with your actual model path before running.

---

## Run

```bash
python3 python/vehicle_counter.py
```

Press `q` to quit.

---

## Current Counting Method

This starter version:
- uses detection center points
- counts when the center enters the ROI
- keeps a list of previously counted nearby points to reduce double counts

That makes it a good learning and portfolio version, even though more advanced systems may later use full object tracking.

---

## How to Use This Repo

Start with:
- `docs/counting_logic_notes.md`
- `docs/roi_and_label_notes.md`
- `docs/testing_workflow.md`

Then run:
- `python/vehicle_counter.py`

Use:
- `templates/vehicle_counting_project_template.md`

for future traffic or counting writeups.

---

## Author Notes

This repo is intentionally simple and readable. It is meant to be the clean first version of a vehicle counting pipeline before adding OCR, tracking, logging, or richer analytics.
