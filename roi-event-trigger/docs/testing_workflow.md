# Testing Workflow

## Step 1: Confirm model path

Make sure the `.tflite` model file exists.

## Step 2: Confirm camera opens

Run the script and verify frames are being read.

## Step 3: Confirm ROI is drawn

Make sure the ROI rectangle appears on the video feed.

## Step 4: Confirm detections draw

Hold objects in view and verify:
- boxes appear
- labels appear
- center points appear

## Step 5: Confirm trigger behavior

Move an object so its center enters the ROI and verify:
- box color changes
- `ROI TRIGGERED` appears
- snapshot saves if enabled

## What to confirm overall

- detection works
- ROI draws correctly
- trigger logic behaves as expected
- exit is clean
