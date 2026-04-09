"""
color_classifier_from_detections.py

Color classification example using object detection, crop extraction, and HSV-based heuristics.

This script:
- opens a camera source
- runs MediaPipe object detection
- crops each detected object
- estimates a simple dominant color label from the crop
- draws the label and color result on the frame

This is a clean starter example for color-aware CV systems.

Before running:
- update MODEL_PATH
- update CAMERA_SOURCE if needed
"""

from pathlib import Path

import cv2
import numpy as np
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision

MODEL_PATH = "/path/to/efficientdet_lite0.tflite"
CAMERA_SOURCE = 0
MIN_CONFIDENCE = 0.45
MAX_RESULTS = 10


def classify_color_bgr(crop: np.ndarray) -> str:
    """
    Estimate a simple color label from an object crop using average HSV values.
    This is intentionally lightweight and heuristic-based.
    """
    if crop is None or crop.size == 0:
        return "Unknown"

    hsv = cv2.cvtColor(crop, cv2.COLOR_BGR2HSV)

    # Use a central region to reduce background influence a bit.
    h, w = hsv.shape[:2]
    x1 = int(w * 0.25)
    y1 = int(h * 0.25)
    x2 = int(w * 0.75)
    y2 = int(h * 0.75)
    center = hsv[y1:y2, x1:x2]

    if center.size == 0:
        center = hsv

    mean_h = float(np.mean(center[:, :, 0]))
    mean_s = float(np.mean(center[:, :, 1]))
    mean_v = float(np.mean(center[:, :, 2]))

    # Simple heuristics.
    if mean_v < 60:
        return "Black"
    if mean_s < 40 and mean_v > 180:
        return "White"
    if mean_s < 50 and 80 <= mean_v <= 180:
        return "Gray/Silver"

    # OpenCV hue is 0-179.
    if mean_h < 10 or mean_h >= 170:
        return "Red"
    if 10 <= mean_h < 20:
        return "Orange/Yellow"
    if 20 <= mean_h < 35:
        return "Yellow"
    if 35 <= mean_h < 85:
        return "Green"
    if 85 <= mean_h < 130:
        return "Blue"
    if 130 <= mean_h < 170:
        return "Purple/Pink"

    return "Unknown"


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

        frame_h, frame_w = frame.shape[:2]

        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)
        result = detector.detect(mp_image)

        for detection in result.detections:
            bbox = detection.bounding_box
            x, y = int(bbox.origin_x), int(bbox.origin_y)
            w, h = int(bbox.width), int(bbox.height)

            x1 = max(0, x)
            y1 = max(0, y)
            x2 = min(frame_w, x + w)
            y2 = min(frame_h, y + h)

            crop = frame[y1:y2, x1:x2]
            color_label = classify_color_bgr(crop)

            category = detection.categories[0]
            label = category.category_name
            score = category.score

            cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
            cv2.putText(
                frame,
                f"{label} {score:.2f}",
                (x1, max(20, y1 - 28)),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.55,
                (0, 255, 0),
                2
            )
            cv2.putText(
                frame,
                f"Color: {color_label}",
                (x1, max(20, y1 - 8)),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.55,
                (0, 255, 255),
                2
            )

        cv2.imshow("Color Classification from Detections", frame)

        if (cv2.waitKey(1) & 0xFF) == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
