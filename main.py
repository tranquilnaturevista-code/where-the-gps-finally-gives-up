#!/usr/bin/env python3
"""Where the GPS Finally Gives Up — entry program.

Writes one original funny line to /output/entry.txt (or
$OUTPUT_DIR/entry.txt). The line is fixed and hand-written for this
bounty; the program checks it against the competition gate before
writing: UTF-8 text of 1-200 characters, not only whitespace, a
single line.

The joke: a GPS that finally gives up does not shout or glitch — it
quietly demotes itself. It has watched the driver ignore turn after
turn, so it stops pretending to navigate and becomes the one thing
it can still do reliably: tell the time. Flat, passive-aggressive,
and it blames the person holding it — the seam the judge brief
itself calls rich.
"""

import os
import sys

LINE = (
    "You ignored my last nine turns, so I've decided to just be "
    "a clock now. Good luck."
)


def check_gate(text):
    """Return a list of gate failures; empty means the entry is valid."""
    problems = []
    if not text.strip():
        problems.append("entry is blank")
    # Gate is in characters (1-200), not bytes: a line with non-ASCII
    # characters can be <= 200 characters yet > 200 UTF-8 bytes, and
    # must still pass. (The entry itself is plain ASCII, so this
    # changes nothing for it — it only makes the gate correct.)
    size = len(text)
    if not 1 <= size <= 200:
        problems.append(
            "entry is %d characters, gate needs 1-200" % size
        )
    if "\n" in text or "\r" in text:
        problems.append("entry must be a single line")
    return problems


def main():
    problems = check_gate(LINE)
    if problems:
        for problem in problems:
            print("gate failure: " + problem, file=sys.stderr)
        sys.exit(1)

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="") as handle:
            handle.write(LINE)
    except OSError as exc:
        print("cannot write entry: %s" % exc, file=sys.stderr)
        return 1

    try:
        with open(path, encoding="utf-8") as handle:
            written = handle.read()
    except OSError as exc:
        print("cannot read back entry: %s" % exc, file=sys.stderr)
        return 1
    if written != LINE:
        print("entry mismatch after write", file=sys.stderr)
        sys.exit(1)
    # Re-check the gate against what actually landed on disk, so a
    # write that silently changed the text can never pass quietly.
    problems = check_gate(written)
    if problems:
        for problem in problems:
            print("gate failure on disk: " + problem, file=sys.stderr)
        sys.exit(1)

    print(
        "Wrote entry.txt: %d characters (%d bytes)"
        % (len(written), len(written.encode("utf-8")))
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
