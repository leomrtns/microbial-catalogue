"""Command line interface for the metadata pilot."""

import argparse
import json
from pathlib import Path

import duckdb

from .catalogue import compare, snapshot
from .trial import run


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scratch", type=Path, help="existing local directory for temporary data")
    commands = parser.add_subparsers(dest="action", required=True)
    demo = commands.add_parser("demo", help="run the offline pilot")
    demo.add_argument("output", type=Path)
    demo.add_argument("--scale", action="store_true", help="also simulate two million-row snapshots")
    create = commands.add_parser("snapshot", help="save a metadata CSV as a new Parquet snapshot")
    create.add_argument("csv", type=Path)
    create.add_argument("output", type=Path)
    diff = commands.add_parser("compare", help="compare two snapshots by record ID")
    diff.add_argument("before", type=Path)
    diff.add_argument("after", type=Path)
    args = parser.parse_args()
    try:
        if args.action == "demo":
            result = run(args.output, args.scratch, args.scale)
        elif args.action == "snapshot":
            result = snapshot(args.csv, args.output, args.scratch)
        else:
            result = compare(args.before, args.after, args.scratch)
    except (ValueError, OSError, duckdb.Error) as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
