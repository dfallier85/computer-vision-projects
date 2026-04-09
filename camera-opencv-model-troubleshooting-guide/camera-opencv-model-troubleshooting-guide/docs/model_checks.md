# Model Checks

## Main point

A lot of inference failures are just file problems.

## What to confirm

- file path is correct
- file exists
- file is non-empty
- file is the correct model type for the code
- the script can actually access that path from its current environment

## Good quick checks

Examples:
```bash
ls -lh /path/to/model.tflite
file /path/to/model.tflite
```

## Common model-side problems

- typo in path
- model file not copied where expected
- zero-byte model file
- wrong model for the code path
- container path vs host path mismatch
- mounted volume not present

## Practical advice

Before debugging inference API calls, print the model path in the script and verify it is the exact file you think it is.
