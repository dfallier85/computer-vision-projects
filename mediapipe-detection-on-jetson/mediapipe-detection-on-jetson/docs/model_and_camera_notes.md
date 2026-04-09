# Model and Camera Notes

## Model path

The script expects a local `.tflite` model path.

Example:
- `efficientdet_lite0.tflite`

If the model path is wrong, detection will not start.

## Camera source

The default camera source is:

- `0`

That usually means the default webcam.

You may need to change this for:
- USB camera index changes
- IP streams
- CSI camera pipelines
- other capture setups

## Good habit

Before debugging MediaPipe itself, prove that:
- the model file exists
- the camera opens correctly in OpenCV
- frames are actually being received
