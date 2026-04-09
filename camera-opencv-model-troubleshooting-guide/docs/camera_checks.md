# Camera Checks

## Basic goal

Prove whether the camera can be opened and whether frames can actually be read.

## Good first checks

### Confirm the device exists

Examples:
```bash
ls /dev/video*
```

### Test simple OpenCV capture

Use a tiny script or one-liner to confirm:
- camera opens
- frames are returned

### Check camera index

`0` is common, but not guaranteed.

Try:
- `0`
- `1`
- `2`

if multiple cameras or virtual devices exist.

## Common camera-side problems

- wrong camera index
- device busy from another app
- disconnected USB camera
- unsupported capture backend
- CSI / GStreamer pipeline mismatch
- no permission to access the device

## Good rule

If the camera does not open in a tiny test script, do not debug ROI logic, detection logic, or OCR yet.
