#!/usr/bin/env python3
# MIT — see LICENSE.
"""Santa explains the wrong gift, blaming workshop software.

Beats: his trademark laugh curdling into an apology, elves who
enabled autocomplete on the wish list, and a puppy swapped for
a plunger at cruising altitude.
"""

import os

CAP = 200
FRAGMENTS = {
    "greeting": "Ho ho ho\u2014sorry!",
    "blame": "The elves put autocomplete on your wish list,",
    "swap": 'and "puppy" became "plunger" at 30,000 feet.',
}
ORDER = ("greeting", "blame", "swap")


def render():
    """Stitch the beats in story order with single spaces."""
    return " ".join(FRAGMENTS[key] for key in ORDER)


def validate(text):
    """Enforce one line, 1..200 chars, all joke anchors present."""
    anchors = ["Ho ho ho", "autocomplete", "puppy", "plunger", "30,000 feet"]
    missing = [a for a in anchors if a not in text]
    if missing:
        raise SystemExit(f"missing anchors: {missing}")
    if not 1 <= len(text) <= CAP:
        raise SystemExit(f"length {len(text)} outside 1..{CAP}")
    if "\n" in text or "\r" in text:
        raise SystemExit("excuse must be a single line")
    return text


def out_dir():
    """Harness-provided folder wins; /output is the fallback."""
    for var in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        if os.getenv(var):
            return os.environ[var]
    return "/output"


def write_entry(text):
    folder = out_dir()
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(f"{target}: {len(text)}/{CAP}")


if __name__ == "__main__":
    write_entry(validate(render()))
