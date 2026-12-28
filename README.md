# api-pulse

[![CI](https://github.com/Marius-Heinzmann/api-pulse/actions/workflows/ci.yml/badge.svg)](https://github.com/Marius-Heinzmann/api-pulse/actions/workflows/ci.yml)

A lightweight Python CLI tool to check API health and availability using only the Python standard library at runtime.

## Current Status

Release `v0.2.0` is ready. Currently includes:
- Editable install and global `api-pulse` CLI entry point via `pyproject.toml`
- Basic CLI structure with `argparse` and `--version` flag
- Configurable request timeout via `--timeout` (default: `5.0` seconds)
- Optional structured JSON output via `--json`
- Friendly message and exit code `1` when no URL is provided
- URL health checker (`check_url`) using `urllib` with HTTP/URL error handling and latency measurement in milliseconds
- Multi-URL CLI output (`[OK]` / `[FAIL]`) with exit code `1` if any check fails
- Offline `pytest` unit tests for CLI and checker logic (including `monkeypatch` mocks)

## Requirements

- Python 3
- `setuptools` and `pytest` (for installation and running tests only)

## Installation

python3 -m pip install setuptools
python3 -m pip install --no-build-isolation -e .

## Usage

# Show version
api-pulse --version

# Check one or more URLs
api-pulse https://example.com https://does-not-exist.invalid

# Set a custom timeout in seconds
api-pulse --timeout 2.0 https://example.com

# Output results as JSON
api-pulse --json --timeout 2.0 https://example.com

# Run without URLs (exits with code 1 and a helpful message)
api-pulse

## Running Tests

pytest -v

## Roadmap

- [x] Check API URLs via HTTP (`urllib`) and report status codes
- [x] Measure response latency in milliseconds
- [x] Tag `v0.1.0` release
- [x] Add `pyproject.toml` for editable installs
- [x] Add GitHub Actions CI workflow
- [x] Add JSON output and timeout options (`v0.2.0`)
