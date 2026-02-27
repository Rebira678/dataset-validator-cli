# Explanation

## What problem does this project solve?

This tool validates CSV datasets before they are used in AI/ML pipelines. 
It detects schema mismatches, missing values, duplicate rows, and basic numeric range violations. 
The goal is to prevent bad data from entering training or evaluation workflows.

## Design decisions

The validation logic is implemented as small, pure functions to make them easily testable. 
The CLI layer is separated from the core logic to maintain clean architecture and allow unit testing without invoking the command line.

The `--strict` flag was added to support CI-style validation. 
When enabled, the program exits with a non-zero status code if validation fails, making it suitable for automated pipelines.

Dependencies are pinned in `requirements.txt` to ensure reproducible builds. 
The Dockerfile installs dependencies before copying source code to optimize Docker layer caching.

## Why this approach works

The solution is deterministic, test-covered, and reproducible both locally and in Docker. 
All validation checks are independent and composable.

## Known limitation

The tool currently loads the entire CSV file into memory. 
For very large datasets, a streaming approach would be more memory-efficient.