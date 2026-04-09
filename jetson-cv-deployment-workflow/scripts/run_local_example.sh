#!/bin/bash
# run_local_example.sh
#
# Starter example for launching a Jetson CV project locally.
# Adapt paths, env activation, and script name to your project.

set -e

PROJECT_DIR="$HOME/my_cv_project"

echo "Changing to project directory..."
cd "$PROJECT_DIR"

# Example optional virtual environment activation:
# source .venv/bin/activate

echo "Running local CV script..."
python3 python/my_cv_script.py
