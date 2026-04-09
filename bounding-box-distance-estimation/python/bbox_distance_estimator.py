"""
bbox_distance_estimator.py

Bounding-box distance estimation example using object detection and a simple
monocular distance formula.

This script:
- opens a camera source
- runs MediaPipe object detection
- estimates object distance from the bounding-box width
- draws the estimated distance on the frame

This is a starter reference, not a precision metrology system.

Before running:
- update MODEL_PATH
- update CAMERA_SOURCE if needed
- calibrate KNOWN_WIDTH and FOCAL_LENGTH_PIXELS for your setup
"""

from pathlib import Path

import cv2
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision

MODEL_PATH = "/path/to/efficientdet_lite0.tflite"
CAMERA_SOURCE = 0
MIN_CONFIDENCE = 0.45
MAX_RESULTS = 10

# Example calibration values. These must be adjusted for your real setup.
KNOWN_WIDTH = 0.20          # meters, approximate real object width
FOCAL_LENGTH_PIXELS = 700.0 # derived from calibration image(s)


def estimate_distance_meters(real_width_m: float, focal_length_px: float, bbox_width_px: float):
    """Estimate distance using a basic pinhole-camera-style formula."""
    if bbox_width_px <= 0:
        return None
    return (real_width_m * focal_length_px) / bbox_width_px


def make_detector(model_path: str):
    base_options = python.BaseOptions(model_asset_path=model_path)
    options = vision.ObjectDetectorOptions(
        base_options=base_options,
        score_threshold=MIN_CONFIDENCE,
        max_results=MAX_RESULTS,
    )
    return vision.ObjectDetector.create_from_options(options)


def main():
    if not Path(MODEL_PATH).exists():
        raise FileNotFoundError(f"Model file not found: {MODEL_PATH}")

    detector = make_detector(MODEL_PATH)

    cap = cv2.VideoCapture(CAMERA_SOURCE)
    if not cap.isOpened():
        raise RuntimeError("Could not open camera source")

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)
        result = detector.detect(mp_image)

        for detection in result.detections:
            bbox = detection.bounding_box
            x, y = int(bbox.origin_x), int(bbox.origin_y)
            w, h = int(bbox.width), int(bbox.height)

            category = detection.categories[0]
            label = category.category_name
            score = category.score

            distance_m = estimate_distance_meters(KNOWN_WIDTH, FOCAL_LENGTH_PIXELS, float(w))

            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
            cv2.putText(
                frame,
                f"{label} {score:.2f}",
                (x, max(20, y - 28)),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.55,
                (0, 255, 0),
                2
            )

            if distance_m is not None:
                cv2.putText(
                    frame,
                    f"Dist: {distance_m:.2f} m",
                    (x, max(20, y - 8)),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.55,
                    (0, 255, 255),
                    2
                )

        cv2.imshow("Bounding Box Distance Estimation", frame)

        if (cv2.waitKey(1) & 0xFF) == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
