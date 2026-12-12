import argparse
import json

from agents.deploy import SiteDeployer


def build(brief: str) -> dict:
    """Run the offline DRAGO planning pipeline."""
    from agents.orchestrator import Orchestrator

    return Orchestrator().run(brief)


def main(argv=None):
    parser = argparse.ArgumentParser(prog="drago")
    sub = parser.add_subparsers(dest="command", required=True)
    for command, help_text in (
        ("build", "Generate an offline site plan."),
        ("dry-run", "Preview the deployment boundary without publishing."),
    ):
        sub.add_parser(command, help=help_text).add_argument("--brief", required=True)

    args = parser.parse_args(argv)
    try:
        plan = build(args.brief)
    except ValueError as exc:
        parser.error(str(exc))
    result = SiteDeployer(plan).apply() if args.command == "dry-run" else plan
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
