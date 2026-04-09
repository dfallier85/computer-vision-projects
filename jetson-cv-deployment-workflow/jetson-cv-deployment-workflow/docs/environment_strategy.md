# Environment Strategy

## Main point

A Jetson CV project needs one clearly defined runtime path.

That means:
- local Python env
- or Docker
- or a named virtual environment

Do not leave it vague.

## Local environment benefits

- easier quick edits
- direct device access
- less container setup overhead

## Local environment risks

- dependency drift
- package conflicts
- “works on this shell only” problems

## Docker benefits

- cleaner reproducibility
- easier isolation
- better alignment with some Jetson workflows

## Docker risks

- volume mount confusion
- device mapping issues
- GUI and camera access complexity
- image/tag mismatch

## Good rule

Pick the main runtime path for the project and document it first.
Then document the backup or alternate path if needed.
