"""Convert a top-level JSON array into compact JSON Lines."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any


def array_to_jsonl(source: str) -> str:
    """Parse a JSON array and return one compact JSON value per line."""
    value: Any = json.loads(source)
    if not isinstance(value, list):
        raise ValueError("JSON root must be an array")
    if not value:
        return ""
    return "".join(json.dumps(item, ensure_ascii=False, separators=(",", ":"), allow_nan=False) + "\n" for item in value)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Convert a JSON array into JSON Lines.")
    parser.add_argument("input", help="UTF-8 JSON file, or - for standard input")
    parser.add_argument("output", help="JSONL output file, or - for standard output")
    args = parser.parse_args(argv)
    try:
        if args.input == "-":
            source = sys.stdin.read()
        else:
            source_path = Path(args.input)
            if args.output != "-" and source_path.resolve() == Path(args.output).resolve():
                raise ValueError("input and output paths must be different")
            source = source_path.read_text(encoding="utf-8-sig")
        result = array_to_jsonl(source)
        if args.output == "-":
            sys.stdout.write(result)
        else:
            Path(args.output).write_text(result, encoding="utf-8", newline="\n")
    except (OSError, UnicodeError, json.JSONDecodeError, ValueError) as exc:
        print(f"json-array-flattener: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
