from dataclasses import dataclass
import time
from urllib import error, request



@dataclass 
class CheckResult:

    url: str
    ok: bool
    status_code: int | None
    latency_ms: float | None
    error: str | None

def check_url(url: str, timeout: float = 5.0) -> CheckResult:
    try:
        start = time.perf_counter()
        with request.urlopen(url, timeout=timeout) as response:
            latency_ms = round((time.perf_counter() - start) * 1000, 2)
            return CheckResult(
                url=url, 
                ok=200 <= response.status < 400, 
                status_code=response.status, 
                latency_ms=latency_ms, 
                error=None,
                )   
    except error.HTTPError as err:
        latency_ms = round((time.perf_counter() - start) * 1000, 2)
        return CheckResult(
            url=url, 
            ok=False, 
            status_code=err.code, 
            latency_ms=latency_ms, 
            error=f"HTTP {err.code}",
        )
    except error.URLError as err:
        latency_ms = round((time.perf_counter() - start) * 1000, 2)
        return CheckResult(
            url=url, 
            ok=False, 
            status_code=None, 
            latency_ms=latency_ms, 
            error=str(err.reason),
            )