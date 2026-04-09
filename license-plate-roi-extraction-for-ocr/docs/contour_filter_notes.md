# Contour Filter Notes

## Main idea

The script looks for contours whose bounding boxes have plate-like properties.

## Current heuristics

The candidate filter uses:
- aspect ratio roughly between `2.0` and `6.5`
- minimum area threshold

That is intentionally simple and readable.

## Why this works

Many license plates appear as fairly wide rectangles.

By filtering for that shape, the script can ignore many irrelevant contours.

## Important limitation

These heuristics are not universal.

Plate appearance changes with:
- country or state format
- camera angle
- image resolution
- glare
- distance
- crop quality

That means tuning is normal.

## Good future upgrades

- contour scoring instead of first-best filtering
- rotated rectangle handling
- plate corner detection
- perspective warp before OCR
