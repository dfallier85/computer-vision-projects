# Container vs Local Notes

## Main point

Both local and Docker workflows can be valid. What matters is knowing which one the project actually depends on.

## Local run

Good when:
- you need simplicity
- direct device testing is faster
- the environment is stable

## Docker run

Good when:
- you want stronger reproducibility
- you already use containerized Jetson workflows
- the project depends on a known container stack

## Common Docker pain points

- model path exists on host but not in container
- camera device not mapped
- display not forwarded
- wrong container tag
- wrong mounted project folder

## Practical advice

If using Docker, document:
- image name
- tag
- mount paths
- camera / device flags
- display settings

If using local Python, document:
- interpreter path
- virtual environment name
- package versions if important
