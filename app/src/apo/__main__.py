"""Command-line entry point for the desktop application."""

from apo.bootstrap import run_application


def main() -> int:
    return run_application()


if __name__ == "__main__":
    raise SystemExit(main())
