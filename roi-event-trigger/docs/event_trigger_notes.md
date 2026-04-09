# Event Trigger Notes

## What counts as a trigger?

In this script, a trigger happens when at least one detected object center falls inside the ROI during a frame.

## Current behavior

When triggered, the script:
- changes box color
- shows `ROI TRIGGERED`
- can optionally save a snapshot

## Why this matters

This is the point where a vision script stops being only visual and starts becoming event-driven.

That opens the door to:
- logging
- notifications
- snapshots
- MQTT messages
- robot or PLC signals

## Good next upgrades

- debounce logic
- cooldown windows
- trigger only for selected labels
- trigger persistence across multiple frames
