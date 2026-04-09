# Quick Terminal Checks

## Check camera devices

```bash
ls /dev/video*
```

## Check Python interpreter

```bash
which python3
python3 -V
```

## Check imports

```bash
python3 -c "import cv2; print(cv2.__version__)"
python3 -c "import mediapipe; print(mediapipe.__version__)"
```

## Check model file

```bash
ls -lh /path/to/model.tflite
file /path/to/model.tflite
```

## Check OpenCV GUI package suspicion

```bash
pip list | grep opencv
```

## Why these help

These checks separate:
- hardware problems
- environment problems
- model file problems
- package problems
