#!/usr/bin/env python3
"""The Funniest Thing Your Phone Would Say.

Writes one line -- the funniest thing a phone would say if it could talk,
in the phone's own voice -- to /output/entry.txt.

The line: a phone that has watched its owner for years finally says the
quiet part out loud. One clear idea (the neglected partner), one earned
turn (it is not a device, it is the longest relationship), short enough
to repeat to a friend the same day.
"""

import os
import sys

# The entry: 148 characters, one line, one sentence each side of the dash.
LINE = (
    "You charge me all night, ignore me all day, and only pick me up "
    "when you're bored on the toilet. "
    "I'm not your phone \u2014 I'm your longest relationship."
)

MAX_CHARS = 200


def main() -> int:
    text = LINE
    if not (1 <= len(text) <= MAX_CHARS):
        print(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}",
              file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if text != text.strip() or not text.strip():
        print("entry must not be only whitespace", file=sys.stderr)
        return 1
    text.encode("utf-8")  # raises if not valid UTF-8-encodable text

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    os.chmod(path, 0o644)
    # Read it back: the grader reads the file, so what is on disk is the entry.
    with open(path, "r", encoding="utf-8", newline="\n") as f:
        on_disk = f.read()
    if on_disk != text + "\n":
        print("round-trip mismatch on entry.txt", file=sys.stderr)
        return 1
    print(f"wrote {len(text)} chars, 1 line -> {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
