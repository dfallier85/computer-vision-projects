"""
plate_roi_extractor.py

License plate ROI extraction example using OpenCV preprocessing and contour filtering.

This script:
- opens a camera or video source
- lets you select a vehicle crop region with the mouse
- processes that crop to find a likely license plate candidate
- shows intermediate views and the best candidate ROI

This project is focused on the plate ROI extraction stage before OCR.

Before running:
- update CAMERA_SOURCE if needed
"""

from pathlib import Path

import cv2
import numpy as np

CAMERA_SOURCE = 0
WINDOW_MAIN = "Vehicle Frame"
WINDOW_PLATE = "Plate Candidate"
WINDOW_EDGES = "Plate Edges"

selection_start = None
selection_end = None
current_frame = None
vehicle_crop = None


def mouse_callback(event, x, y, flags, param):
    """Allow click-drag selection of a vehicle crop."""
    global selection_start, selection_end, current_frame, vehicle_crop

    if event == cv2.EVENT_LBUTTONDOWN:
        selection_start = (x, y)
        selection_end = (x, y)

    elif event == cv2.EVENT_MOUSEMOVE and selection_start is not None:
        selection_end = (x, y)

    elif event == cv2.EVENT_LBUTTONUP:
        selection_end = (x, y)

        x1 = min(selection_start[0], selection_end[0])
        y1 = min(selection_start[1], selection_end[1])
        x2 = max(selection_start[0], selection_end[0])
        y2 = max(selection_start[1], selection_end[1])

        if current_frame is not None and x2 > x1 and y2 > y1:
            vehicle_crop = current_frame[y1:y2, x1:x2].copy()

        selection_start = None
        selection_end = None


def extract_plate_candidate(crop: np.ndarray):
    """
    Try to find a likely plate ROI using grayscale, bilateral filtering,
    edge detection, morphology, and contour filtering.
    """
    if crop is None or crop.size == 0:
        return None, None

    gray = cv2.cvtColor(crop, cv2.COLOR_BGR2GRAY)
    blur = cv2.bilateralFilter(gray, 9, 75, 75)
    edges = cv2.Canny(blur, 75, 200)

    kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (5, 3))
    morph = cv2.morphologyEx(edges, cv2.MORPH_CLOSE, kernel, iterations=1)

    contours, _ = cv2.findContours(morph, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    best_candidate = None
    best_bbox = None
    best_area = 0

    for cnt in contours:
        x, y, w, h = cv2.boundingRect(cnt)
        area = w * h
        aspect_ratio = w / float(h) if h > 0 else 0

        # Rough plate heuristics. Tune as needed for your images.
        if 2.0 < aspect_ratio < 6.5 and area > 500:
            if area > best_area:
                best_area = area
                best_candidate = crop[y:y + h, x:x + w].copy()
                best_bbox = (x, y, w, h)

    overlay = crop.copy()
    if best_bbox is not None:
        x, y, w, h = best_bbox
        cv2.rectangle(overlay, (x, y), (x + w, y + h), (0, 255, 0), 2)
        cv2.putText(
            overlay,
            "Plate Candidate",
            (x, max(20, y - 10)),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (0, 255, 0),
            2
        )

    return best_candidate, morph if morph is not None else overlay


def main():
    global current_frame, vehicle_crop

    cap = cv2.VideoCapture(CAMERA_SOURCE)
    if not cap.isOpened():
        raise RuntimeError("Could not open camera source")

    cv2.namedWindow(WINDOW_MAIN)
    cv2.setMouseCallback(WINDOW_MAIN, mouse_callback)

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        current_frame = frame.copy()
        display = frame.copy()

        if selection_start is not None and selection_end is not None:
            cv2.rectangle(display, selection_start, selection_end, (255, 255, 0), 2)

        cv2.putText(
            display,
            "Drag to select a vehicle crop",
            (20, 30),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 255, 255),
            2
        )

        cv2.imshow(WINDOW_MAIN, display)

        if vehicle_crop is not None:
            candidate, edges = extract_plate_candidate(vehicle_crop)

            cv2.imshow("Vehicle Crop", vehicle_crop)
            cv2.imshow(WINDOW_EDGES, edges)

            if candidate is not None:
                cv2.imshow(WINDOW_PLATE, candidate)

        key = cv2.waitKey(1) & 0xFF
        if key == ord("q"):
            break
        elif key == ord("c"):
            vehicle_crop = None

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
