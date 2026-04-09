# License Plate ROI Extraction for OCR

A practical GitHub-style guide for extracting a likely license plate region from a vehicle image using OpenCV preprocessing and contour filtering.

This project focuses on the stage before OCR. That matters because OCR only works well when the input image is clean enough and tightly cropped enough to give the text a fair chance.

This is a strong computer vision portfolio piece because it shows:
- staged vision pipeline design
- image preprocessing
- contour-based region filtering
- preparation for OCR instead of pretending OCR works magically on raw frames

---

## What This Project Covers

- selecting a vehicle crop from a live frame
- preprocessing with grayscale and bilateral filtering
- edge detection
- morphological cleanup
- contour filtering for plate-like shapes
- showing the best plate candidate ROI
- a clean starter script for OCR-prep pipelines

---

## Why This Matters

A lot of OCR projects fail because they jump straight from a full image to text extraction.

The plate ROI stage is where you improve your odds.

It turns:
- "I have a car image"

into:

- "I have a smaller, more plate-like image region ready for OCR"

That is a real pipeline step, not just wishful thinking.

---

## Folder Structure

```text
license-plate-roi-extraction-for-ocr/
├── README.md
├── python/
│   └── plate_roi_extractor.py
├── docs/
│   ├── preprocessing_notes.md
│   ├── contour_filter_notes.md
│   └── testing_workflow.md
├── templates/
│   └── plate_ocr_project_template.md
└── .gitignore
```

---

## Requirements

- Python 3
- OpenCV
- NumPy
- camera or video source

Install dependencies:

```bash
pip3 install opencv-python numpy
```

---

## Run

```bash
python3 python/plate_roi_extractor.py
```

Controls:
- drag with mouse to select a vehicle crop
- press `c` to clear the current crop
- press `q` to quit

---

## Current Method

This starter version:
- assumes you select the vehicle area manually
- searches for plate-like contours inside that crop
- uses aspect ratio and area heuristics to pick the best candidate

That makes it a clean learning and portfolio stage before combining it with:
- automatic vehicle detection
- OCR
- logging
- color classification

---

## How to Use This Repo

Start with:
- `docs/preprocessing_notes.md`
- `docs/contour_filter_notes.md`
- `docs/testing_workflow.md`

Then run:
- `python/plate_roi_extractor.py`

Use:
- `templates/plate_ocr_project_template.md`

for future OCR-related writeups.

---

## Author Notes

This repo is intentionally focused on the ROI extraction stage. It is meant to be the clean middle step between vehicle detection and text recognition.
