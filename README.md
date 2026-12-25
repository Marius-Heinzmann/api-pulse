# api-pulse

A lightweight Python CLI tool to check API health and availability using only the Python standard library at runtime.

## Current Status

Early work-in-progress (`v0.1.0` target). Currently includes:
- Basic CLI structure with `argparse`
- `--version` flag
- Friendly message and exit code `1` when no URL is provided
- Initial `pytest` unit tests

## Requirements

- Python 3
- `pytest` (for running tests only)

## Usage

```bash
# Show version
PYTHONPATH=src python3 -m api_pulse.cli --version

# Run without URLs (exits with code 1 and a helpful message)
PYTHONPATH=src python3 -m api_pulse.cli