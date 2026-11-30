#!/usr/bin/env python3
"""make.fun entry: The Funniest Gym Excuse.

Writes one line — an excuse for skipping the gym today — to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Python 3.13, standard library only, deterministic, no network, no secrets.
"""

import os
import sys

ENTRY = "I went to the gym today, but the treadmill saw me coming and filed a restraining order."


def main() -> int:
    line = ENTRY.strip()

    # Gate self-check: UTF-8 text, 1 to 200 characters, not only
    # whitespace, single line.
    if not line:
        print("gate failed: entry is empty", file=sys.stderr)
        return 1
    if len(line) > 200:
        print(f"gate failed: entry is {len(line)} characters (> 200)", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("gate failed: entry is not a single line", file=sys.stderr)
        return 1
    encoded = line.encode("utf-8")  # raises if not valid UTF-8
    assert encoded.decode("utf-8") == line

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")

    print(f"wrote {path}: {len(line)} characters")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
