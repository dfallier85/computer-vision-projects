# Counting Logic Notes

## Main idea

The script counts a vehicle when the center point of its detection box enters the counting ROI.

That keeps the counting rule:
- simple
- visual
- fast
- easy to explain

## Anti-double-counting rule

This starter version stores previously counted center points and checks whether a new point is close to one that was already counted.

That helps reduce repeated counting of the same vehicle across nearby frames.

## Limitation

This is not full tracking.

In more advanced systems, you may later want:
- object IDs
- centroid tracking
- tracker-assisted counting
- line-crossing logic

But this version is a strong foundation and easy to understand.
