# Environment Checks

## Why this matters

A script may fail because the wrong interpreter or environment is being used.

## Common problems

- package installed in one virtual environment but script run from another
- IDE using different interpreter than terminal
- notebook kernel not using same env
- conflicting OpenCV installs
- MediaPipe installed in one place, missing in another

## Good checks

Examples:
```bash
which python3
python3 -V
python3 -c "import cv2; print(cv2.__version__)"
python3 -c "import mediapipe; print(mediapipe.__version__)"
```

If using a virtual environment:
```bash
which python
pip list | grep opencv
pip list | grep mediapipe
```

## Practical rule

When behavior makes no sense, verify the active interpreter before assuming the code is wrong.
