# Testing Workflow

## Step 1: Confirm model path

Make sure the `.tflite` model file exists.

## Step 2: Confirm camera opens

Run the script and verify frames appear.

## Step 3: Confirm detections draw

Hold a detectable object in view and verify:
- box appears
- label appears
- distance text appears

## Step 4: Check estimate behavior

Move the object closer and farther away and confirm:
- estimated distance changes in the expected direction
- closer objects show smaller distance values
- farther objects show larger distance values

## Step 5: Tune calibration values

Adjust:
- `KNOWN_WIDTH`
- `FOCAL_LENGTH_PIXELS`

until the estimates are at least reasonable for your setup.

## What to confirm overall

- model loads
- camera works
- estimate updates live
- calibration changes affect results as expected
