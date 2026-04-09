# OpenCV GUI Checks

## Main point

Sometimes OpenCV capture works but GUI display fails.

That is a different problem.

## Typical symptoms

- `cv2.imshow()` throws an error
- window never appears
- window appears and instantly closes
- remote session cannot display GUI
- Qt / highgui warnings appear

## Common causes

- OpenCV built without GUI backend support
- headless OpenCV package installed instead of GUI-capable one
- running over a remote session without display support
- missing display environment variables
- Jetson / Linux desktop session issue

## Good checks

- print whether frames are being read before display call
- test a tiny `imshow` script with a static image
- verify whether your environment is headless
- confirm you did not install only `opencv-python-headless` when you need display windows

## Important reminder

A GUI failure does not mean the camera failed.
A camera failure does not mean the model failed.

Keep them separated.
