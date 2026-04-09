# Launch and Test Workflow

## Before launch

Confirm:
- correct device
- correct camera connected
- correct Python or Docker environment
- model file present
- display method understood

## Local launch pattern

Example:
```bash
python3 python/my_cv_script.py
```

## Wrapper script pattern

Example:
```bash
./run_local_example.sh
```

This is often better because it can:
- activate env
- export needed variables
- change into the project directory
- run the right script consistently

## Quick validation checklist

Before demo time:
- import test passes
- model path valid
- camera opens
- detections or outputs appear
- no major warnings blocking function
- system exits cleanly

## Good habit

Do one short test run right before any important demo instead of assuming yesterday’s success still applies.
