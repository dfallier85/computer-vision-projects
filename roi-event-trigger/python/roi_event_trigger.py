"""
roi_event_trigger.py

ROI-based event triggering example using MediaPipe object detection and OpenCV.

This script:
- opens a camera feed
- runs object detection
- draws a rectangular ROI
- checks whether detected object centers enter the ROI
- displays an on-screen trigger message
- can optionally save snapshots when triggered

Before running:
- update MODEL_PATH
- update CAMERA_SOURCE if needed
"""

import os
import time
from pathlib import Path

import cv2
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision

MODEL_PATH = "/path/to/efficientdet_lite0.tflite"
CAMERA_SOURCE = 0
MIN_CONFIDENCE = 0.45
MAX_RESULTS = 10
SAVE_SNAPSHOTS = False
SNAPSHOT_DIR = "snapshots"

# ROI as fractions of frame size: (x1, y1, x2, y2)
ROI_FRAC = (0.25, 0.25, 0.75, 0.75)


def point_in_roi(px: int, py: int, roi: tuple[int, int, int, int]) -> bool:
    x1, y1, x2, y2 = roi
    return x1 <= px <= x2 and y1 <= py <= y2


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

    if SAVE_SNAPSHOTS:
        os.makedirs(SNAPSHOT_DIR, exist_ok=True)

    detector = make_detector(MODEL_PATH)
    cap = cv2.VideoCapture(CAMERA_SOURCE)
    if not cap.isOpened():
        raise RuntimeError("Could not open camera source")

    last_save_time = 0.0
    save_cooldown_sec = 1.0

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        frame_h, frame_w = frame.shape[:2]

        x1 = int(ROI_FRAC[0] * frame_w)
        y1 = int(ROI_FRAC[1] * frame_h)
        x2 = int(ROI_FRAC[2] * frame_w)
        y2 = int(ROI_FRAC[3] * frame_h)
        roi = (x1, y1, x2, y2)

        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)
        result = detector.detect(mp_image)

        triggered = False

        cv2.rectangle(frame, (x1, y1), (x2, y2), (255, 255, 0), 2)
        cv2.putText(
            frame,
            "ROI",
            (x1, max(20, y1 - 10)),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (255, 255, 0),
            2
        )

        for detection in result.detections:
            bbox = detection.bounding_box
            bx, by = int(bbox.origin_x), int(bbox.origin_y)
            bw, bh = int(bbox.width), int(bbox.height)
            cx, cy = bx + bw // 2, by + bh // 2

            category = detection.categories[0]
            label = category.category_name
            score = category.score

            inside = point_in_roi(cx, cy, roi)
            color = (0, 255, 0) if inside else (0, 0, 255)

            if inside:
                triggered = True

            cv2.rectangle(frame, (bx, by), (bx + bw, by + bh), color, 2)
            cv2.circle(frame, (cx, cy), 4, color, -1)
            cv2.putText(
                frame,
                f"{label} {score:.2f}",
                (bx, max(20, by - 10)),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.55,
                color,
                2
            )

        if triggered:
            cv2.putText(
                frame,
                "ROI TRIGGERED",
                (30, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                1.0,
                (0, 255, 0),
                3
            )

            now = time.time()
            if SAVE_SNAPSHOTS and (now - last_save_time) > save_cooldown_sec:
                filename = os.path.join(SNAPSHOT_DIR, f"trigger_{int(now)}.jpg")
                cv2.imwrite(filename, frame)
                last_save_time = now

        cv2.imshow("ROI Event Trigger", frame)

        if (cv2.waitKey(1) & 0xFF) == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
