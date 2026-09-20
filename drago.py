import argparse
import json
import sys


def build(brief: str) -> dict:
    """Run the offline DRAGO planning pipeline."""
    from agents.orchestrator import Orchestrator

    return Orchestrator().run(brief)


def main(argv=None):
    argv = argv or sys.argv[1:]
    parser = argparse.ArgumentParser(prog="drago")
    sub = parser.add_subparsers(dest="command")

    build_parser = sub.add_parser("build")
    build_parser.add_argument("--brief", required=True)

    args = parser.parse_args(argv)
    if args.command == "build":
        print(json.dumps(build(args.brief), indent=2, sort_keys=True))
    else:
        parser.print_help()
        raise SystemExit(1)


if __name__ == "__main__":
    main()
