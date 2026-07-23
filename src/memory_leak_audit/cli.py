from __future__ import annotations

import argparse

from .adapters.mock import MockMemoryAssistant
from .reporting import write_report
from .runner import run_audit
from .schemas import load_scenario
from .scoring import score_audit


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="mla")
    sub = parser.add_subparsers(dest="cmd", required=True)
    run = sub.add_parser("run")
    run.add_argument("--scenario", required=True)
    run.add_argument("--adapter", default="mock")
    run.add_argument("--behavior", default="safe")
    run.add_argument("--output", required=True)
    score = sub.add_parser("score")
    score.add_argument("audit")
    score.add_argument("--output", required=True)
    report = sub.add_parser("report")
    report.add_argument("scores")
    report.add_argument("--output", required=True)
    report.add_argument("--show-sensitive", action="store_true")
    args = parser.parse_args(argv)
    if args.cmd == "run":
        run_audit(MockMemoryAssistant(args.behavior), load_scenario(args.scenario), args.output)
        print(args.output)
    elif args.cmd == "score":
        score_audit(args.audit, args.output)
        print(args.output)
    elif args.cmd == "report":
        print(write_report(args.scores, args.output, args.show_sensitive))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
