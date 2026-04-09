# Bounding-Box Distance Estimation

A practical GitHub-style guide for estimating object distance from a camera using object detection and bounding-box size.

This project is useful when you want a simple monocular estimate of how far an object is from the camera without immediately jumping to stereo vision, depth cameras, or more advanced calibration pipelines.

This is a strong computer vision portfolio piece because it shows:
- object detection
- camera geometry thinking
- real-world measurement reasoning
- practical limitations and calibration awareness

---

## What This Project Covers

- MediaPipe object detection with OpenCV
- bounding-box-based distance estimation
- a basic pinhole-camera-style formula
- on-screen display of estimated distance
- calibration notes and limitations
- a clean starter script for distance-aware CV systems

---

## Why This Matters

Detection tells you what an object is.  
Distance estimation starts telling you where it is relative to the camera.

That is a major step toward more useful perception systems.

It turns:
- "I found an object"

into:

- "I found an object and I have an estimate of how far away it is"

That opens the door to:
- proximity logic
- camera-relative measurement
- robot approach decisions
- simple warning systems

---

## Folder Structure

```text
bounding-box-distance-estimation/
├── README.md
├── python/
│   └── bbox_distance_estimator.py
├── docs/
│   ├── calibration_notes.md
│   ├── formula_and_limitations.md
│   └── testing_workflow.md
├── templates/
│   └── distance_estimation_project_template.md
└── .gitignore
```

---

## Requirements

- Python 3
- OpenCV
- MediaPipe
- a supported `.tflite` detection model
- camera source

Install dependencies:

```bash
pip3 install opencv-python mediapipe numpy
```

---

## Example Method

This starter version estimates distance using:

```text
distance = (real_width * focal_length_pixels) / bbox_width_pixels
```

That means you need:
- an approximate real object width
- a focal-length-in-pixels estimate from calibration
- a visible bounding box width in pixels

---

## Important Reminder

This is not a precision measurement system.

Accuracy depends heavily on:
- camera calibration
- lens distortion
- object orientation
- how well the detection box matches the actual object width
- whether the object class has a predictable real size

Still, it is a useful and teachable starting point.

---

## Run

```bash
python3 python/bbox_distance_estimator.py
```

Press `q` to quit.

---

## How to Use This Repo

Start with:
- `docs/calibration_notes.md`
- `docs/formula_and_limitations.md`
- `docs/testing_workflow.md`

Then run:
- `python/bbox_distance_estimator.py`

Use:
- `templates/distance_estimation_project_template.md`

for future perception writeups.

---

## Author Notes

This repo is intentionally simple and readable. It is meant to show the first practical step from plain detection toward distance-aware perception.
