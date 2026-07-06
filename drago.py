import argparse
import json
import sys


def build(brief: str) -> dict:
    """Run the full DRAGO build pipeline."""
    from agents.orchestrator import Orchestrator

    return Orchestrator().run(brief)


def _print_human(result: dict) -> None:
    print(f"DRAGO build — {result['status']}  (brief: {result['brief']!r})")
    for stage in result["trace"]:
        marker = "✓" if stage["status"] == "ok" else "✗"
        print(f"\n[{marker}] {stage['agent']}")
        for step in stage["reasoning"]:
            print(f"    - {step}")
        if stage["error"]:
            print(f"    ! {stage['error']}")


def main(argv=None):
    argv = argv or sys.argv[1:]
    parser = argparse.ArgumentParser(prog="drago", description="AI website engineering pipeline")
    sub = parser.add_subparsers(dest="command")

    build_parser = sub.add_parser("build", help="run the full agent pipeline on a business brief")
    build_parser.add_argument("--brief", required=True)
    build_parser.add_argument("--json", action="store_true", help="emit the full plan as JSON")

    args = parser.parse_args(argv)
    if args.command == "build":
        result = build(args.brief)
        if args.json:
            print(json.dumps(result, indent=2))
        else:
            _print_human(result)
        raise SystemExit(0 if result["status"] == "ok" else 2)
    parser.print_help()
    raise SystemExit(1)


if __name__ == "__main__":
    main()
