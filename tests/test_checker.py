from api_pulse import checker
from urllib import error
from api_pulse.checker import check_url

class _DummyResponse:
    def __init__(self, status: int) -> None:
        self.status = status

    def __enter__(self) -> "_DummyResponse":
        return self

    def __exit__(self, exc_type, exc, tb) -> bool:
        return False


def test_check_url_success(monkeypatch) -> None:
    def fake_urlopen(url: str, timeout: float = 5.0) -> _DummyResponse:
        return _DummyResponse(status=200)

    monkeypatch.setattr(checker.request, "urlopen", fake_urlopen)

    result = checker.check_url("https://example.com/health")

    assert result.url == "https://example.com/health"
    assert result.ok is True
    assert result.status_code == 200
    assert result.error is None
    assert result.latency_ms is not None

def test_check_url_http_error(monkeypatch) -> None:
    def fake_urlopen(url: str, timeout: float = 5.0):
        raise error.HTTPError(
            url=url,
            code=404,
            msg="Not Found",
            hdrs=None,
            fp=None,
        )

    monkeypatch.setattr(checker.request, "urlopen", fake_urlopen)

    result = checker.check_url("https://example.com/missing")

    assert result.url == "https://example.com/missing"
    assert result.ok is False
    assert result.status_code == 404
    assert result.error == "HTTP 404"
    assert result.latency_ms is not None


def test_check_url_url_error(monkeypatch) -> None:
    def fake_urlopen(url: str, timeout: float = 5.0):
        raise error.URLError(reason="Name or service not known")

    monkeypatch.setattr(checker.request, "urlopen", fake_urlopen)

    result = checker.check_url("https://does-not-exist.invalid")

    assert result.url == "https://does-not-exist.invalid"
    assert result.ok is False
    assert result.status_code is None
    assert result.error == "Name or service not known"
    assert result.latency_ms is not None

def test_check_url_passes_timeout(monkeypatch):
    captured = {}

    class DummyResponse:
        status = 200

        def __enter__(self):
            return self

        def __exit__(self, exc_type, exc, tb):
            return False

    def fake_urlopen(req, timeout=None):
        captured["timeout"] = timeout
        return DummyResponse()

    monkeypatch.setattr("api_pulse.checker.request.urlopen", fake_urlopen)

    result = check_url("https://example.com", timeout=1.5)

    assert result.ok is True
    assert captured["timeout"] == 1.5