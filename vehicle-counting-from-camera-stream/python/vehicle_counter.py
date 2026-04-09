"""
vehicle_counter.py

Vehicle counting example using MediaPipe object detection and OpenCV.

This script:
- opens a camera or stream source
- runs object detection
- filters for vehicle labels
- draws a count ROI
- counts vehicles when their detection center enters the ROI
- displays the running total

This is a simple reference version.
It does not use full object tracking, so it is best treated as a starter pipeline.

Before running:
- update MODEL_PATH
- update CAMERA_SOURCE if needed
"""

from pathlib import Path

import cv2
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision

MODEL_PATH = "/path/to/efficientdet_lite0.tflite"
CAMERA_SOURCE = 0
MIN_CONFIDENCE = 0.40
MAX_RESULTS = 20

# ROI as fractions of frame size: (x1, y1, x2, y2)
ROI_FRAC = (0.20, 0.45, 0.80, 0.95)

# Adjust labels if your model uses different names.
VEHICLE_LABELS = {"car", "truck", "bus", "motorcycle"}

counted_points = []
vehicle_count = 0


def point_in_roi(px: int, py: int, roi: tuple[int, int, int, int]) -> bool:
    x1, y1, x2, y2 = roi
    return x1 <= px <= x2 and y1 <= py <= y2


def already_counted(px: int, py: int, distance_thresh: int = 40) -> bool:
    """
    Return True if this center point is close to a previously counted point.
    This is a simple anti-double-counting rule for the starter version.
    """
    for old_x, old_y in counted_points:
        if abs(px - old_x) < distance_thresh and abs(py - old_y) < distance_thresh:
            return True
    return False


def make_detector(model_path: str):
    base_options = python.BaseOptions(model_asset_path=model_path)
    options = vision.ObjectDetectorOptions(
        base_options=base_options,
        score_threshold=MIN_CONFIDENCE,
        max_results=MAX_RESULTS,
    )
    return vision.ObjectDetector.create_from_options(options)


def main():
    global vehicle_count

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

        h, w = frame.shape[:2]

        x1 = int(ROI_FRAC[0] * w)
        y1 = int(ROI_FRAC[1] * h)
        x2 = int(ROI_FRAC[2] * w)
        y2 = int(ROI_FRAC[3] * h)
        roi = (x1, y1, x2, y2)

        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)
        result = detector.detect(mp_image)

        cv2.rectangle(frame, (x1, y1), (x2, y2), (255, 255, 0), 2)
        cv2.putText(
            frame,
            "COUNT ROI",
            (x1, max(20, y1 - 10)),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (255, 255, 0),
            2,
        )

        for detection in result.detections:
            bbox = detection.bounding_box
            bx, by = int(bbox.origin_x), int(bbox.origin_y)
            bw, bh = int(bbox.width), int(bbox.height)
            cx, cy = bx + bw // 2, by + bh // 2

            category = detection.categories[0]
            label = category.category_name.lower()
            score = category.score

            if label not in VEHICLE_LABELS:
                continue

            inside = point_in_roi(cx, cy, roi)
            color = (0, 255, 0) if inside else (0, 0, 255)

            cv2.rectangle(frame, (bx, by), (bx + bw, by + bh), color, 2)
            cv2.circle(frame, (cx, cy), 4, color, -1)
            cv2.putText(
                frame,
                f"{label} {score:.2f}",
                (bx, max(20, by - 10)),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.55,
                color,
                2,
            )

            if inside and not already_counted(cx, cy):
                counted_points.append((cx, cy))
                vehicle_count += 1

        cv2.putText(
            frame,
            f"Vehicle Count: {vehicle_count}",
            (30, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            1.0,
            (0, 255, 255),
            3,
        )

        cv2.imshow("Vehicle Counting", frame)

        if (cv2.waitKey(1) & 0xFF) == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
