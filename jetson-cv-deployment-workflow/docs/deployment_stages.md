# Deployment Stages

## Goal

Move from “development script” to “repeatable runnable system.”

## Stage 1: Confirm the base environment

Before touching your project, confirm:
- Jetson boots cleanly
- camera is available
- Python or Docker environment is known
- required packages can import

## Stage 2: Organize the project

Make sure the project has a structure for:
- code
- model files
- data or sample inputs
- launch scripts
- notes / docs

## Stage 3: Lock down paths

Know exactly:
- where the model lives
- where the script lives
- where outputs go
- what camera source is expected

## Stage 4: Build one launch path

Have at least one command that you know works.

That may be:
- local Python launch
- Docker launch
- shell script wrapper

## Stage 5: Validate before demoing

Before any demo or presentation, verify:
- imports work
- model path works
- camera opens
- frames process
- output display or logging works
- quit / shutdown works cleanly

## Stage 6: Document what matters

Write down:
- device
- OS
- package environment
- launch command
- model path
- camera source
- known issues
