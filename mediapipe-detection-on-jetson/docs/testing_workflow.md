# Testing Workflow

## Step 1: Confirm the model path

Make sure the `.tflite` file exists where the script expects it.

## Step 2: Confirm the camera opens

Run the script and verify there is no:
- camera open error
- blank frame issue

## Step 3: Confirm detections draw

Hold objects in view and confirm:
- bounding boxes appear
- labels appear
- confidence text appears

## Step 4: Confirm stability

Let the script run for a bit and check for:
- crashes
- frame freezes
- GUI issues
- model loading problems

## What to confirm overall

- model loads
- camera opens
- inference runs
- drawing works
- exit works cleanly
