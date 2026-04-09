# Troubleshooting Workflow

## Goal

Find the actual failure point in a CV pipeline without guessing.

## Step 1: Define the symptom

Write down:
- exact error text
- whether the script exits or hangs
- whether a window appears
- whether the camera LED or device indicator changes
- whether the issue started after a package update, reboot, or environment change

Do not start with assumptions.

---

## Step 2: Separate capture from inference

Ask:
- can OpenCV open the camera at all?
- can it read frames?
- does the failure happen before model loading?
- does it happen only after inference starts?

This is the main fork.

---

## Step 3: Separate GUI from processing

Sometimes the script is working, but the display path is broken.

Ask:
- are frames being read but not displayed?
- is `cv2.imshow()` failing?
- are you on a headless system or remote session?
- is this an OpenCV GUI build issue?

---

## Step 4: Verify the model independently

Before blaming MediaPipe or inference code:
- confirm the model file exists
- confirm the file is non-empty
- confirm the path is correct
- confirm the script is looking in the same environment / filesystem you think it is

---

## Step 5: Check the environment

A lot of failures come from:
- wrong Python interpreter
- wrong virtual environment
- missing package in the active env
- conflicting OpenCV install
- running from a notebook or IDE that uses a different interpreter

---

## Step 6: State the conclusion cleanly

Use statements like:
- camera opened successfully but no frames were returned
- frames were returned but GUI display failed
- model path was incorrect
- model file existed but was invalid or empty
- script was running in the wrong Python environment
