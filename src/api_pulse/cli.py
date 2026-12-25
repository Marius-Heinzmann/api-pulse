import argparse
from api_pulse import __version__

def build_parser():
    parser = argparse.ArgumentParser(prog="api-pulse", description="Simple API health monitor")
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    parser.add_argument("urls", nargs="*", help="One or more API URLs to check")

    return parser


def main(argv: list[str] | None = None) -> int:
  parser = build_parser()
  args = parser.parse_args(argv)
  if not args.urls:
     print("No URL provided. Pass one or more URLs to check.")
     return 1
  else:
    return 0


if __name__ == "__main__":
  raise SystemExit(main())