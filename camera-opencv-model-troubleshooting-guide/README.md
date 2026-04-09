# Camera / OpenCV / Model Troubleshooting Guide

A practical GitHub-style guide for debugging common computer vision failures involving:
- camera access
- OpenCV display and capture issues
- model path and loading problems
- inference startup failures
- environment and dependency mismatches

This repo is meant to capture a real troubleshooting workflow for Jetson and Linux CV projects.

---

## What This Project Covers

- how to isolate camera problems from model problems
- how to separate OpenCV GUI issues from inference issues
- how to verify model files and paths
- how to check dependency and environment problems
- how to document findings cleanly
- reusable checklists and templates

---

## Why This Matters

A lot of CV projects fail before the “real” logic even starts.

The problem is often not:
- ROI logic
- counting logic
- OCR logic
- distance logic

It is usually one of these:
- camera will not open
- GUI window will not display
- model path is wrong
- model file is invalid
- dependencies are mismatched
- the script is running in the wrong environment

This repo helps you stop guessing.

---

## Folder Structure

```text
camera-opencv-model-troubleshooting-guide/
├── README.md
├── docs/
│   ├── troubleshooting_workflow.md
│   ├── camera_checks.md
│   ├── opencv_gui_checks.md
│   ├── model_checks.md
│   └── environment_checks.md
├── checklists/
│   └── cv_fault_checklist.md
├── examples/
│   ├── common_failure_cases.md
│   └── quick_terminal_checks.md
├── templates/
│   └── cv_issue_report_template.md
└── .gitignore
```

---

## Core Troubleshooting Philosophy

Do not change five things at once.

Work in layers:

1. Can the camera open?
2. Can OpenCV read frames?
3. Can OpenCV show frames?
4. Does the model file exist and load?
5. Does inference start?
6. Is the script running in the right environment?
7. Is this a dependency or GUI problem instead of a CV logic problem?

That structure saves a lot of time.

---

## How to Use This Repo

Start with:
- `docs/troubleshooting_workflow.md`

Then review:
- `docs/camera_checks.md`
- `docs/opencv_gui_checks.md`
- `docs/model_checks.md`
- `docs/environment_checks.md`

Use:
- `checklists/cv_fault_checklist.md`

for live debugging sessions.

Examples:
- `examples/common_failure_cases.md`
- `examples/quick_terminal_checks.md`

For documentation:
- `templates/cv_issue_report_template.md`

---

## Author Notes

This repo is intentionally practical. The goal is to help you find the actual failure point before you waste time changing good code.
