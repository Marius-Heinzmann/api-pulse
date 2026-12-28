import pytest
import json 

from api_pulse import __version__
from api_pulse.cli import main


def test_main_without_urls_prints_friendly_message_and_returns_one(capsys):
    # Verify missing URLs produce a helpful message and exit code 1.
    exit_code = main([])
    captured = capsys.readouterr()

    assert exit_code == 1
    assert "No URL provided" in captured.out


def test_version_flag_exits_with_zero_and_shows_version(capsys):
    # Verify --version prints the configured package version.
    with pytest.raises(SystemExit) as exc_info:
        main(["--version"])

    captured = capsys.readouterr()
    assert exc_info.value.code == 0
    assert __version__ in captured.out

import json

from api_pulse.checker import CheckResult
from api_pulse.cli import main


def test_main_json_output(monkeypatch, capsys):
    def fake_check_url(url, timeout=5.0):
        return CheckResult(
            url=url,
            ok=False,
            status_code=None,
            latency_ms=12.34,
            error="timed out",
        )

    monkeypatch.setattr("api_pulse.cli.check_url", fake_check_url)

    exit_code = main(["--json", "--timeout", "0.5", "https://example.com"])
    captured = capsys.readouterr()

    assert exit_code == 1
    data = json.loads(captured.out)
    assert data == [
        {
            "url": "https://example.com",
            "ok": False,
            "status_code": None,
            "latency_ms": 12.34,
            "error": "timed out",
        }
    ]