from __future__ import annotations
import argparse
import sys
import json
from .parser import parse_entries
from .utils import dedupe_items
from .exporters import to_json, to_markdown


def build_argparser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="rssagg", description="Aggregate simple JSON entries")
    p.add_argument("input", help="Path to JSON file with entries[]")
    p.add_argument("--format", choices=["json", "md"], default="json")
    return p


def main(argv=None) -> int:
    argv = argv if argv is not None else sys.argv[1:]
    args = build_argparser().parse_args(argv)
    with open(args.input, "r", encoding="utf-8") as f:
        data = json.load(f)
    items = parse_entries(data.get("entries", []))
    items = dedupe_items(items)
    if args.format == "json":
        out = to_json(items)
    else:
        out = to_markdown(items)
    sys.stdout.write(out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
