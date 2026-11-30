#!/usr/bin/env python3
"""make.fun entry: The Funniest Gym Excuse.

Writes one line — an excuse for skipping the gym today — to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The joke's mechanics: the narrator claims they DID show up ("I went to
the gym today"), which sets up the expectation of a workout, then the
payoff flips the blame onto the equipment itself — the treadmill "saw me
coming and filed a restraining order", as if the narrator's reputation
for skipping workouts is so bad that even the machine legally barred
them from approaching it. The humour lands because a restraining order
is a human legal device applied to a piece of gym equipment, and because
the excuse pretends the gym rejected the narrator rather than the other
way round.

Python 3.13, standard library only, deterministic, no network, no secrets.
"""

import os
import sys

ENTRY = "I went to the gym today, but the treadmill saw me coming and filed a restraining order."


def verify(line: str) -> list[str]:
    """Return a list of gate failures for `line` (empty means it passes).

    Gates: UTF-8 text, 1 to 200 characters, not only whitespace, a
    single line, ends with a period, and contains no double spaces.
    """
    failures: list[str] = []
    if not line:
        failures.append("entry is empty")
    if len(line) > 200:
        failures.append(f"entry is {len(line)} characters (> 200)")
    if "\n" in line or "\r" in line:
        failures.append("entry is not a single line")
    if line and not line.endswith("."):
        failures.append("entry does not end with a period")
    if "  " in line:
        failures.append("entry contains double spaces")
    try:
        encoded = line.encode("utf-8")
    except UnicodeEncodeError as exc:
        failures.append(f"entry is not valid UTF-8: {exc}")
    else:
        if encoded.decode("utf-8") != line:
            failures.append("entry does not round-trip as UTF-8")
    return failures


def main() -> int:
    line = ENTRY.strip()

    # Gate self-check: collect every failure before deciding.
    failures = verify(line)
    if failures:
        for failure in failures:
            print(f"gate failed: {failure}", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")

    print(f"wrote {path}: {len(line)} characters")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
