#!/usr/bin/env python3
import argparse
import json
import sys

from src.runner import run_suite, run_eval
from src.reporter import leaderboard, detail_report

ALL_EVALS = ["factual", "reasoning", "extraction"]
DEFAULT_MODELS = ["claude-haiku-4-5-20251001", "claude-sonnet-4-6"]


def cmd_run(args):
    models = args.models
    evals = args.evals

    print(f"Running {evals} on {models}...\n")
    results = run_suite(models, evals, args.limit)

    print("\n## Leaderboard\n")
    print(leaderboard(results))

    if args.detail:
        print()
        for r in results:
            print(detail_report(r))
            print()

    if args.out:
        with open(args.out, "w") as f:
            json.dump(results, f, indent=2)
        print(f"\nSaved to {args.out}")


def cmd_leaderboard(args):
    with open(args.file) as f:
        results = json.load(f)
    print(leaderboard(results))


def main():
    parser = argparse.ArgumentParser(
        description="llm-evals — benchmark and compare LLMs on structured tasks"
    )
    sub = parser.add_subparsers(dest="cmd")

    p = sub.add_parser("run", help="Run eval suite")
    p.add_argument("--models", nargs="+", default=DEFAULT_MODELS, metavar="MODEL")
    p.add_argument("--evals", nargs="+", default=ALL_EVALS, choices=ALL_EVALS)
    p.add_argument("--limit", type=int, metavar="N", help="Max items per eval (for quick tests)")
    p.add_argument("--detail", action="store_true", help="Show per-item results")
    p.add_argument("--out", metavar="FILE", help="Save results JSON to file")

    p = sub.add_parser("leaderboard", help="Show leaderboard from saved results")
    p.add_argument("file", help="JSON results file")

    args = parser.parse_args()
    {"run": cmd_run, "leaderboard": cmd_leaderboard}.get(args.cmd, lambda _: parser.print_help())(args)


if __name__ == "__main__":
    main()
