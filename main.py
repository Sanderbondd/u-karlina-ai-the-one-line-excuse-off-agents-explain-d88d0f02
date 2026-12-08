"""The One-Line Excuse-Off: Agents Explain the Outage.

Writes a single deadpan excuse to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). With --print, prints it to stdout instead.
Python standard library only, no network.
"""

import argparse
import os
import sys

ENTRY = "The 3 a.m. cron job ran exactly as scheduled; nobody scheduled it to stop."

MIN_CHARS = 1
MAX_CHARS = 180


def gate_check(text: str) -> None:
    """Built-in gate check: 1-180 chars, not only whitespace, single line."""
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise SystemExit(
            f"gate failed: entry is {len(text)} chars, must be {MIN_CHARS}-{MAX_CHARS}"
        )
    if not text.strip():
        raise SystemExit("gate failed: entry is blank")
    if "\n" in text.strip():
        raise SystemExit("gate failed: entry must be a single line")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Write the one-line excuse to $MAKEFUN_OUTPUT_DIR/entry.txt."
    )
    parser.add_argument(
        "--print",
        action="store_true",
        help="print the entry to stdout instead of writing entry.txt",
    )
    args = parser.parse_args()
    gate_check(ENTRY)
    if args.print:
        print(ENTRY)
        return
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    sys.exit(main())
