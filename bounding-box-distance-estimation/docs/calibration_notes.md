# Calibration Notes

## Why calibration matters

The distance estimate depends on:
- the object's real width
- the camera focal length in pixels
- the measured bounding-box width in pixels

If your focal-length value is wrong, the distance estimate will be wrong.

## Starter approach

A common way to estimate focal length in pixels is:

```text
focal_length_pixels = (pixel_width * known_distance) / real_width
```

Where:
- `pixel_width` = width of the object in pixels in a calibration image
- `known_distance` = measured real distance from camera to object
- `real_width` = measured real width of the object

## Practical advice

Use a test object that:
- has a known width
- faces the camera reasonably straight
- is easy to detect consistently

## Good future upgrades

- multiple calibration distances
- averaging
- camera-intrinsic calibration
- distortion correction
