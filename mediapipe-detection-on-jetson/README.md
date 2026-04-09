# MediaPipe Object Detection on Jetson

A practical GitHub-style guide for running MediaPipe object detection on a Jetson or other Linux system using Python, OpenCV, and a TFLite model.

This project is a foundation piece for computer vision work because it gives you the basic detection pipeline that later grows into:
- ROI filtering
- event triggering
- vehicle counting
- OCR prep
- distance estimation
- color classification

---

## What This Project Covers

- basic MediaPipe object detection setup
- loading a TFLite detection model
- opening a camera feed
- running detection frame by frame
- drawing bounding boxes and labels
- a clean starter script for later CV projects

---

## Why This Matters

This is the core perception layer.

Once this works, you can build more advanced logic on top of it instead of fighting the basic camera-model-inference loop every time.

---

## Folder Structure

```text
mediapipe-detection-on-jetson/
├── README.md
├── python/
│   └── mediapipe_object_detection.py
├── docs/
│   ├── setup_notes.md
│   ├── model_and_camera_notes.md
│   └── testing_workflow.md
├── templates/
│   └── cv_project_template.md
└── .gitignore
```

---

## Requirements

- Python 3
- OpenCV
- MediaPipe
- NumPy
- a working camera or stream source
- a supported `.tflite` detection model

Install dependencies:

```bash
pip3 install opencv-python mediapipe numpy
```

---

## Example Model

A common starter model is:

- `efficientdet_lite0.tflite`

Update the script to point to the correct local model path.

---

## Run

```bash
python3 python/mediapipe_object_detection.py
```

Press `q` to quit.

---

## How to Use This Repo

Start with:
- `docs/setup_notes.md`
- `docs/model_and_camera_notes.md`
- `docs/testing_workflow.md`

Then run:
- `python/mediapipe_object_detection.py`

Use:
- `templates/cv_project_template.md`

for future computer vision writeups.

---

## Author Notes

This repo is intentionally simple and readable. It is meant to be a clean starting point for later computer vision projects on Jetson.
