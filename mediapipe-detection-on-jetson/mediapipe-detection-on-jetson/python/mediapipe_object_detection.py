"""
mediapipe_object_detection.py

Basic MediaPipe object detection example for Jetson or Linux.
This is a clean portfolio / learning script that:
- opens a camera
- loads a TFLite detection model
- runs MediaPipe object detection
- draws bounding boxes and labels
- shows the annotated video feed

Before running:
- update MODEL_PATH
- update CAMERA_SOURCE if needed
"""

from pathlib import Path

import cv2
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision


# -----------------------------
# User settings
# -----------------------------
MODEL_PATH = "/path/to/efficientdet_lite0.tflite"
CAMERA_SOURCE = 0
MIN_CONFIDENCE = 0.45
MAX_RESULTS = 10


def make_detector(model_path: str):
    """Create and return a MediaPipe object detector."""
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

            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
            cv2.putText(
                frame,
                f"{label} {score:.2f}",
                (x, max(20, y - 10)),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.55,
                (0, 255, 0),
                2
            )

        cv2.imshow("MediaPipe Object Detection", frame)

        if (cv2.waitKey(1) & 0xFF) == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
