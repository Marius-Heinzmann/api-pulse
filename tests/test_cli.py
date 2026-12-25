import pytest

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