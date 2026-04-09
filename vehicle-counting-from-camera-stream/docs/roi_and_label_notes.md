# ROI and Label Notes

## ROI strategy

The script uses a rectangular counting ROI defined as fractions of frame width and height.

That makes it easy to move the counting zone without rewriting the rest of the logic.

## Label filtering

The script filters detections to these labels by default:
- car
- truck
- bus
- motorcycle

## Important reminder

Model label names can vary.

If your model uses different category names, update:
- `VEHICLE_LABELS`

before assuming the detector is broken.

## Good future upgrades

- separate counts by vehicle type
- multiple ROIs
- directional counting
- lane-specific counting
