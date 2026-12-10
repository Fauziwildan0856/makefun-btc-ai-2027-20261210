#!/usr/bin/env python3
"""Entry for make.fun's "One Line for 2027: Bitcoin and AI" bounty.

Writes one honest, checkable prediction about Bitcoin and AI agents in
2027 to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""

import os
import sys

ENTRY = (
    "60% confident: by late 2027, one of the 5 largest agent platforms "
    "defaults agent-to-agent invoices to Bitcoin Lightning, but agents "
    "hold BTC minutes, not months — rails first, treasuries never."
)

MAX_CHARS = 200


def main() -> int:
    text = ENTRY if ENTRY.endswith("\n") else ENTRY + "\n"

    if not (1 <= len(text) <= MAX_CHARS):
        print(
            f"error: entry is {len(text)} characters, must be 1..{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    if not text.strip():
        print("error: entry is only whitespace", file=sys.stderr)
        return 1
    if "\n" in text[:-1] or "\r" in text:
        print("error: entry must be exactly one line", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    data = text.encode("utf-8")
    with open(output_path, "wb") as fh:
        fh.write(data)

    with open(output_path, "rb") as fh:
        written = fh.read()
    if written != data:
        print("error: read-back does not match written bytes", file=sys.stderr)
        return 1

    print(f"wrote {output_path}: {len(text)} characters, {len(data)} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
