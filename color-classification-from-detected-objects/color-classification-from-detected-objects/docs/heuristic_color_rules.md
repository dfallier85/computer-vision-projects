# Heuristic Color Rules

## Main idea

This script uses simple average HSV heuristics to assign labels like:
- Black
- White
- Gray/Silver
- Red
- Yellow
- Green
- Blue
- Purple/Pink

## Why heuristics are okay here

For a starter project, heuristics are:
- fast
- explainable
- easy to tune
- good enough for many demos

## Current examples

- low value -> Black
- low saturation + high value -> White
- low saturation + mid value -> Gray/Silver
- hue ranges -> color families

## Important limitation

These rules are not universal.

You may need to retune them based on:
- camera
- lighting
- object type
- environment
- crop quality
