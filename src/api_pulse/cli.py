import argparse
from api_pulse import __version__
from api_pulse.checker import check_url
import json

def build_parser():
    parser = argparse.ArgumentParser(prog="api-pulse", description="Simple API health monitor")
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    parser.add_argument("urls", nargs="*", help="One or more API URLs to check")
    parser.add_argument("--timeout", type=float, default=5.0, help="Request timeout in seconds (default: 5.0)",)
    parser.add_argument("--json", action="store_true", help="Output results as JSON")
    return parser


def main(argv: list[str] | None = None) -> int:
  parser = build_parser()
  args = parser.parse_args(argv)
  if not args.urls:
     print("No URL provided. Pass one or more URLs to check.")
     return 1
  results = []
  has_failure = False

  for url in args.urls:
     result = check_url(url, timeout=args.timeout)
     results.append(result)
     if not  result.ok:
        has_failure = True

  if args.json:
     payload = [
        {
           "url": r.url,
           "ok": r.ok,
           "status_code": r.status_code,
           "latency_ms": r.latency_ms,
           "error": r.error,
        }
        for r in results
     ]
     print(json.dumps(payload, indent=2))
    
  else:
  
    for r in results:
      
      status = "OK" if r.ok else "FAIL"
      error_suffix = f" ({r.error})" if r.error else ""
      print(f"[{status}] [{r.url}] ({r.status_code}, {r.latency_ms} ms){error_suffix}")

  return 1 if has_failure else 0


if __name__ == "__main__":
  raise SystemExit(main())