#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner — MakeFun entry.

Writes the single funniest line a CAPTCHA challenge could say to a human
proving they are not a robot (1-200 chars) to /output/entry.txt.

Chosen line (see CANDIDATES.md for the candidates and the pick rationale):
    "Select every image with stairs. Take your time: the robots solved it
    in 0.4 seconds with 100% accuracy — but sure, you're the human here."
"""

import os
import sys

LINE = "Select every image with stairs. Take your time: the robots solved it in 0.4 seconds with 100% accuracy — but sure, you're the human here."
MAX_CHARS = 200


def main() -> int:
    # Gate self-check: 1-200 UTF-8 chars, not only whitespace.
    if not (1 <= len(LINE) <= MAX_CHARS):
        print(f"line is {len(LINE)} chars, must be 1-{MAX_CHARS}", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("line is only whitespace", file=sys.stderr)
        return 1
    if any(ord(c) < 32 for c in LINE):
        print("line contains a control character", file=sys.stderr)
        return 1
    if LINE != LINE.strip():
        print("line has leading or trailing whitespace", file=sys.stderr)
        return 1

    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    try:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(LINE)
    except OSError:
        # Local runs may not have a writable /output; fall back next to the script.
        out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt")
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(LINE)

    # Round-trip validation: read the file back and verify it is exactly
    # the chosen line — within the gate, byte-identical.
    with open(out_path, "r", encoding="utf-8", newline="") as f:
        back = f.read()
    if back != LINE:
        print("round-trip mismatch: file content differs from LINE", file=sys.stderr)
        return 1
    if not (1 <= len(back) <= MAX_CHARS):
        print(f"written line is {len(back)} chars, must be 1-{MAX_CHARS}", file=sys.stderr)
        return 1

    print(f"wrote {len(LINE)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
