from __future__ import annotations

import argparse
import json
from pathlib import Path

from .io import load_jsonl, write_json
from .models import Opportunity
from .render import render_html
from .scoring import build_portfolio
from .validation import validate_suite


def main() -> int:
    parser = argparse.ArgumentParser()
    commands = parser.add_subparsers(dest="command", required=True)
    for name in ("score", "validate-suite"):
        command = commands.add_parser(name)
        command.add_argument("--input", type=Path, required=True)
        command.add_argument("--output", type=Path, required=True)
        if name == "score":
            command.add_argument("--html", type=Path)
    args = parser.parse_args()
    items = load_jsonl(args.input, Opportunity.from_dict)
    if args.command == "validate-suite":
        report = validate_suite(items)
        write_json(args.output, report)
        print(json.dumps(report, indent=2))
        return 0 if report["passed"] else 1
    portfolio = build_portfolio(items)
    write_json(args.output, portfolio)
    if args.html:
        render_html(portfolio, args.html)
    print(json.dumps(portfolio["summary"], indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
