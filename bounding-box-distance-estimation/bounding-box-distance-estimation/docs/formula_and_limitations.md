# Formula and Limitations

## Formula

The starter formula used here is:

```text
distance = (real_width * focal_length_pixels) / bbox_width_pixels
```

## What this assumes

This works best when:
- the object is roughly facing the camera
- the measured bounding-box width matches the object's visible real width
- the camera behaves close to the simple pinhole assumption
- the object class has a meaningful known size

## Main limitations

### 1. Bounding boxes are imperfect
Detection boxes may include padding or miss part of the object.

### 2. Real object width may vary
Different cars, bottles, phones, or people may not share one exact width.

### 3. Perspective matters
If the object rotates or tilts, apparent width changes.

### 4. Lens distortion matters
Wide lenses and uncorrected distortion reduce accuracy.

## Why it is still useful

Even with limitations, this method is useful for:
- rough proximity estimates
- demonstrations
- first-pass decision logic
- teaching the geometry idea
