#!/usr/bin/env python3
"""One Emoji for Your Wallet Today.

The entry program for the make.fun bounty of the same name. It writes
exactly one emoji to /output/entry.txt: the melting face. No words,
no letters, no numbers, no trailing newline, nothing else.

Why this emoji: a wallet that has melted away. The face is dissolving,
which is how a drained wallet feels to every trader who has watched
one bleed out -- funny on first sight, painfully accurate on second
thought, and understood instantly with no explanation at all.

The program is deterministic: it reads no input, no clock, no network
and no randomness. Two runs write byte-identical files.
"""

import os
import sys

# U+1FAE0 MELTING FACE -- a single code point, four bytes in UTF-8.
EMOJI = "\U0001FAE0"

ENTRY_FILENAME = "entry.txt"


def output_dir() -> str:
    """Where the grader wants the entry text (MAKEFUN_OUTPUT_DIR)."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> int:
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    target = os.path.join(directory, ENTRY_FILENAME)
    data = EMOJI.encode("utf-8")
    with open(target, "wb") as handle:
        handle.write(data)
    os.chmod(target, 0o644)
    with open(target, "rb") as handle:
        written = handle.read()
    if written != data:
        print("entry.txt is not exactly one emoji", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
