# ROI Logic Notes

## Main idea

The script uses the **center point of each detection box** to decide whether the object is inside the ROI.

That keeps the logic:
- fast
- simple
- easy to understand

## Why center-point logic is useful

It avoids overcomplicating the first version.

Instead of checking overlap percentage or polygon intersections, the script asks one clean question:

- is the detection center inside the ROI?

## Good future upgrades

- polygon ROI instead of rectangle
- overlap-based triggering
- multiple named ROIs
- per-label filtering
