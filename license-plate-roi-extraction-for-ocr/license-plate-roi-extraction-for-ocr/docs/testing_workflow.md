# Testing Workflow

## Step 1: Confirm video source opens

Run the script and verify the live frame appears.

## Step 2: Select a vehicle crop

Drag the mouse around a visible vehicle region.

## Step 3: Confirm crop display

Make sure the selected crop appears in the crop window.

## Step 4: Confirm preprocessing output

Look at the edge / morphology window and confirm structure is visible.

## Step 5: Confirm candidate extraction

Check whether a plate-like ROI appears in the plate candidate window.

## Step 6: Tune if needed

If the candidate is weak or wrong, adjust:
- crop size
- plate angle
- lighting
- contour heuristics in code

## What to confirm overall

- crop selection works
- preprocessing is visible
- contour filtering finds plausible regions
- the candidate window updates correctly
