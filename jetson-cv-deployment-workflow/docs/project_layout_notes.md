# Project Layout Notes

## Goal

Keep the project easy to understand and relaunch later.

## Good basic layout

```text
project/
├── python/
├── models/
├── data/
├── outputs/
├── docs/
└── run.sh
```

## Why this helps

It keeps:
- code separate from models
- inputs separate from outputs
- notes separate from scripts

## Good naming habits

Use obvious names:
- `models/efficientdet_lite0.tflite`
- `python/roi_event_trigger.py`
- `outputs/test_run_01/`

Avoid random files spread across the home directory.

## Practical rule

If you came back to the project in three months, could you tell:
- which model is current
- what script to run
- where outputs go
- how to launch it

If not, the layout needs work.
