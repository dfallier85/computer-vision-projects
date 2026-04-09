# Color Classification from Detected Objects

A practical GitHub-style guide for estimating simple object colors from detection crops using OpenCV and HSV-based heuristics.

This project extends object detection by asking a second useful question:

- not just "what is it?"
- but also "what color does it appear to be?"

That is useful for applications such as:
- vehicle color estimation
- part sorting
- basic scene understanding
- OCR and tracking metadata
- rule-based automation

---

## What This Project Covers

- MediaPipe object detection with OpenCV
- extracting crops from detected bounding boxes
- converting crops to HSV
- using simple heuristics for color labels
- drawing object label and color result on the frame
- a clean starter script for color-aware CV systems

---

## Why This Matters

This adds another layer of perception on top of detection.

It turns:
- "I found a car"

into:

- "I found a car and it looks blue"

That is much more useful for sorting, logging, and downstream logic.

---

## Folder Structure

```text
color-classification-from-detected-objects/
├── README.md
├── python/
│   └── color_classifier_from_detections.py
├── docs/
│   ├── hsv_notes.md
│   ├── heuristic_color_rules.md
│   └── testing_workflow.md
├── templates/
│   └── color_classification_project_template.md
└── .gitignore
```

---

## Requirements

- Python 3
- OpenCV
- MediaPipe
- NumPy
- a supported `.tflite` detection model
- camera source

Install dependencies:

```bash
pip3 install opencv-python mediapipe numpy
```

---

## Example Method

This starter version:
- detects objects
- crops each bounding box
- converts the crop to HSV
- estimates a color label from average HSV values in the crop center

This is intentionally lightweight and explainable.

---

## Important Reminder

This is not perfect color science.

Results depend on:
- lighting
- camera white balance
- reflections
- background influence
- object texture
- crop quality

Still, it is a strong first practical layer for color classification.

---

## Run

```bash
python3 python/color_classifier_from_detections.py
```

Press `q` to quit.

---

## How to Use This Repo

Start with:
- `docs/hsv_notes.md`
- `docs/heuristic_color_rules.md`
- `docs/testing_workflow.md`

Then run:
- `python/color_classifier_from_detections.py`

Use:
- `templates/color_classification_project_template.md`

for future writeups.

---

## Author Notes

This repo is intentionally simple and readable. It is meant to show the first practical step from plain detection toward attribute-aware perception.
