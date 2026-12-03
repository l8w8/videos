import argparse
import json


def main(argv=None):
    parser = argparse.ArgumentParser(prog="waypoint")
    parser.add_argument("--pretty", action="store_true")
    commands = parser.add_subparsers(dest="command", required=True)
    scan = commands.add_parser("scan")
    scan.add_argument("--warehouse", required=True)
    scan.add_argument("--limit", type=int, default=20)
    lookup = commands.add_parser("lookup")
    lookup.add_argument("item")
    lookup.add_argument("--include-retired", action="store_true")
    args = parser.parse_args(argv)
    if args.command == "scan":
        if args.limit < 1:
            print("limit must be positive", file=__import__("sys").stderr)
            return 3
        result = {"warehouse": args.warehouse, "items": [], "limit": args.limit}
    elif args.item == "missing" or (args.item == "retired" and not args.include_retired):
        print(json.dumps({"error": "not_found", "item": args.item}, sort_keys=True,
                         indent=2 if args.pretty else None))
        return 4
    else:
        result = {"item": args.item, "state": "retired" if args.item == "retired" else "active"}
    print(json.dumps(result, sort_keys=True, indent=2 if args.pretty else None))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
