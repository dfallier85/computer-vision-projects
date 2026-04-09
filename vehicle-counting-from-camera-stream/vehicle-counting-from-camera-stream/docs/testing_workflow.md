# Testing Workflow

## Step 1: Confirm model path

Make sure the `.tflite` model file exists where the script expects it.

## Step 2: Confirm camera or stream opens

Run the script and verify frames are being received.

## Step 3: Confirm detections draw

Make sure vehicle detections show:
- boxes
- labels
- center points

## Step 4: Confirm ROI placement

Verify the counting ROI is drawn in the intended area of the scene.

## Step 5: Confirm counting behavior

Move vehicles through the scene and verify:
- the count increases
- obvious double-counting is reduced
- non-vehicle objects are ignored

## What to confirm overall

- model loads
- video source opens
- vehicle labels are recognized
- count updates make sense
- script exits cleanly
