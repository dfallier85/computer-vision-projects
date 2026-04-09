# Jetson CV Deployment Workflow

A practical GitHub-style guide for deploying computer vision projects on Jetson devices in a way that is organized, testable, and reusable.

This repo is not just about writing a script. It is about the full workflow around getting a CV project from “it worked once” to “I can run it again and explain how it is set up.”

This is especially useful for projects involving:
- Jetson AGX Orin
- Jetson Orin Nano
- USB or CSI cameras
- MediaPipe / OpenCV / TFLite pipelines
- Docker or local Python environments
- demos, testing, and repeatable launches

---

## What This Project Covers

- organizing a Jetson-based CV project
- environment planning
- model and data path discipline
- launch workflow
- testing before demo time
- deployment notes for local vs containerized setups
- troubleshooting mindset for repeatable use
- reusable templates and starter scripts

---

## Why This Matters

A lot of CV work fails at deployment, not development.

The code may be fine, but the system still falls apart because of:
- path confusion
- wrong Python environment
- missing model files
- camera source mismatch
- GUI issues
- launch commands nobody wrote down
- Docker mount confusion

This repo helps turn one-off success into a repeatable workflow.

---

## Folder Structure

```text
jetson-cv-deployment-workflow/
├── README.md
├── docs/
│   ├── deployment_stages.md
│   ├── environment_strategy.md
│   ├── project_layout_notes.md
│   ├── launch_and_test_workflow.md
│   └── container_vs_local_notes.md
├── scripts/
│   ├── run_local_example.sh
│   └── run_docker_example.sh
├── templates/
│   └── jetson_cv_project_template.md
└── .gitignore
```

---

## Core Deployment Idea

A Jetson CV project should be easy to answer these questions for:

- What device is this running on?
- What Python environment is being used?
- Where is the model file?
- What camera source is expected?
- How do I launch it?
- How do I verify it is working?
- What is different if I run it in Docker?

If those answers are not written down, the project is not really deployed. It is just remembered.

---

## Typical Deployment Stack

A real Jetson deployment workflow often includes:

- Jetson device
- camera source
- local or Docker-based runtime
- model files
- project folder structure
- launch script
- quick validation tests
- troubleshooting notes

---

## How to Use This Repo

Start with:
- `docs/deployment_stages.md`
- `docs/environment_strategy.md`

Then review:
- `docs/project_layout_notes.md`
- `docs/launch_and_test_workflow.md`
- `docs/container_vs_local_notes.md`

Use:
- `scripts/run_local_example.sh`
- `scripts/run_docker_example.sh`

For future writeups:
- `templates/jetson_cv_project_template.md`

---

## Author Notes

This repo is intentionally about deployment discipline, not just code.  
The goal is to make Jetson CV projects easier to rerun, demo, debug, and hand off later.
