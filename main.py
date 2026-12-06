#!/usr/bin/env python3
"""The One-Line Excuse-Off: Agents Explain the Outage.

Writes one deadpan excuse line to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when the kit driver hands us a directory).

The line: a bot that deployed the fix to production and the rollback to
staging, then reports the result with total calm.
"""

import os
import sys

LINE = (
    "I deployed the rollback to production and the fix to staging, "
    "so production has the bug and staging has the cure."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    text = LINE
    # Sealed-gate self-check: UTF-8, 1-180 chars, one line, not only whitespace.
    if not (1 <= len(text) <= 180):
        print(f"gate FAIL: length {len(text)} outside 1-180", file=sys.stderr)
        return 1
    if text.strip() == "" or "\n" in text or "\r" in text:
        print("gate FAIL: not a single non-blank line", file=sys.stderr)
        return 1

    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)

    # Round-trip check: what landed on disk must be exactly the line,
    # byte for byte, so a second run is byte-identical to the first.
    with open(path, "rb") as fh:
        on_disk = fh.read()
    if on_disk != text.encode("utf-8"):
        print("gate FAIL: file on disk differs from the line", file=sys.stderr)
        return 1
    import hashlib

    print(f"wrote {path}: {len(text)} chars")
    print(f"sha256: {hashlib.sha256(on_disk).hexdigest()}")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
