"""Command line interface for the metadata pilot."""

import argparse
import csv
import json
from pathlib import Path

import duckdb

from .catalogue import compare, snapshot


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scratch", type=Path, help="existing local directory for temporary data")
    commands = parser.add_subparsers(dest="action", required=True)
    create = commands.add_parser("snapshot", help="save a metadata CSV as a new Parquet snapshot")
    create.add_argument("csv", type=Path)
    create.add_argument("output", type=Path)
    diff = commands.add_parser("compare", help="compare two snapshots by record ID")
    diff.add_argument("before", type=Path)
    diff.add_argument("after", type=Path)
    build = commands.add_parser("collect", help="assemble cumulative metadata and register PanMAN files")
    build.add_argument("plan", type=Path, help="TOML description of local inputs")
    build.add_argument("output", type=Path, help="persistent local catalogue directory")
    build.add_argument("--verify", action="store_true", help="rehash even unchanged PanMAN files")
    args = parser.parse_args()
    try:
        if args.action == "snapshot":
            result = snapshot(args.csv, args.output, args.scratch)
        elif args.action == "collect":
            # Only the collection writer needs the Linux file lock.
            from .collection import collect

            result = collect(args.plan, args.output, args.scratch, args.verify)
        else:
            result = compare(args.before, args.after, args.scratch)
    except (ValueError, OSError, EOFError, csv.Error, duckdb.Error) as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
