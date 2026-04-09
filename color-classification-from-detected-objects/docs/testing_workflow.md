# Testing Workflow

## Step 1: Confirm model path

Make sure the `.tflite` model file exists.

## Step 2: Confirm camera opens

Run the script and verify frames appear.

## Step 3: Confirm detections draw

Make sure object boxes and labels appear.

## Step 4: Confirm color labels appear

Check whether color text is drawn for visible objects.

## Step 5: Test with obvious colors

Use objects with clear colors and verify the labels are at least reasonably close.

## Step 6: Tune heuristics if needed

Adjust HSV thresholds if:
- white keeps reading as gray
- black keeps reading as blue
- colored objects are inconsistent

## What to confirm overall

- model loads
- camera works
- color label updates live
- basic color guesses are reasonable
