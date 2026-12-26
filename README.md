# api-pulse

[![CI](https://github.com/Marius-Heinzmann/api-pulse/actions/workflows/ci.yml/badge.svg)](https://github.com/Marius-Heinzmann/api-pulse/actions/workflows/ci.yml)

A lightweight Python CLI tool to check API health and availability using only the Python standard library at runtime.

## Current Status

Release `v0.1.0` is tagged and pushed. Currently includes:
- Basic CLI structure with `argparse` and `--version` flag
- Friendly message and exit code `1` when no URL is provided
- URL health checker (`check_url`) using `urllib` with HTTP/URL error handling and latency measurement in milliseconds
- Multi-URL CLI output (`[OK]` / `[FAIL]`) with exit code `1` if any check fails
- Offline `pytest` unit tests for CLI and checker logic (including `monkeypatch` mocks)

## Requirements

- Python 3
- `pytest` (for running tests only)

## Usage

```bash
# Show version
PYTHONPATH=src python3 -m api_pulse.cli --version

# Check one or more URLs
PYTHONPATH=src python3 -m api_pulse.cli https://example.com https://does-not-exist.invalid

# Run without URLs (exits with code 1 and a helpful message)
PYTHONPATH=src python3 -m api_pulse.cli
```

## Running Tests

```bash
PYTHONPATH=src pytest -v
```

## Roadmap

- [x] Check API URLs via HTTP (`urllib`) and report status codes
- [x] Measure response latency in milliseconds
- [x] Tag `v0.1.0` release
- [ ] Add `pyproject.toml` for editable installs (optional convenience)
- [x] Add GitHub Actions CI workflow
- [ ] Add JSON output and timeout options (`v0.2.0`)