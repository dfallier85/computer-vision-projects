# HSV Notes

## Why HSV is useful

HSV often makes simple color reasoning easier than raw BGR or RGB.

It separates:
- hue
- saturation
- value / brightness

That helps when building lightweight color heuristics.

## OpenCV reminder

In OpenCV:
- Hue is usually `0-179`
- Saturation is `0-255`
- Value is `0-255`

## Why not use the full crop blindly?

The script uses a center region of the crop when possible.

That helps reduce background influence around the edges of the detection box.

## Good future upgrades

- masked color estimation
- histogram-based classification
- per-class color rules
- lighting normalization
