# Setup Notes

## Goal

Get a basic MediaPipe detection pipeline running cleanly before adding more logic.

## Core pieces

You need:
- Python
- OpenCV
- MediaPipe
- a TFLite model
- a working camera source

## Install

```bash
pip3 install opencv-python mediapipe numpy
```

## Jetson note

On Jetson, camera and GUI behavior can vary depending on:
- OS image
- OpenCV build
- whether you are running locally or remotely
- whether the environment has GUI support

That is why it is smart to get the plain detection loop working first before adding ROI logic or more advanced features.
