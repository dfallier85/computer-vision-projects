# Preprocessing Notes

## Goal

Make the plate region easier to isolate before OCR ever starts.

## Current pipeline

The script uses:

1. grayscale conversion
2. bilateral filtering
3. Canny edge detection
4. morphological closing

## Why these steps help

### Grayscale
Removes color complexity and keeps the image focused on intensity structure.

### Bilateral filter
Reduces noise while preserving edges better than a simple blur.

### Canny edges
Highlights strong boundaries that may outline the plate region.

### Morphological closing
Helps connect broken edge fragments so plate-like rectangles are easier to detect as contours.

## Good future upgrades

- adaptive thresholding
- histogram equalization
- perspective correction
- contrast enhancement
- deskewing
