import argparse
from api_pulse import __version__
from api_pulse.checker import check_url

def build_parser():
    parser = argparse.ArgumentParser(prog="api-pulse", description="Simple API health monitor")
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    parser.add_argument("urls", nargs="*", help="One or more API URLs to check")
    parser.add_argument("--timeout", type=float, default=5.0, help="Request timeout in seconds (default: 5.0)",)
    return parser


def main(argv: list[str] | None = None) -> int:
  parser = build_parser()
  args = parser.parse_args(argv)
  if not args.urls:
     print("No URL provided. Pass one or more URLs to check.")
     return 1
  else:
    has_failure = False
    for url in args.urls:
      result = check_url(url, timeout=args.timeout)
      status = "OK" if result.ok else "FAIL"
      error_suffix = f" ({result.error})" if result.error else ""
      print(f"[{status}] [{result.url}] ({result.status_code}, {result.latency_ms} ms){error_suffix}")
      if not result.ok:
         has_failure = True
  return 1 if has_failure else 0


if __name__ == "__main__":
  raise SystemExit(main())