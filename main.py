#!/usr/bin/env python3
"""One-Line Memecoin Pitch -- ReplyAll ($RPLY).

A program that writes one invented memecoin pitch to /output/entry.txt:
a coin name nobody forgets, plus one sentence pitching it with a
completely straight face.

The coin: ReplyAll. Every office worker knows the disaster of the
accidental reply-all -- so the pitch turns that disaster into the coin's
whole mechanism: each one becomes a governance vote, and the whitepaper
is a single email sent to the whole company, twice. Name and pitch need
each other; the joke lands on the first read; the claim is delivered
with a straight face, like a real pitch.

Deterministic: no input, no network, no randomness, no clock -- the same
bytes on every run. build_entry() enforces the sealed scorer's gate
(1-160 characters, one line) before anything is written, so a bad line
fails loudly here instead of silently grading 0 on the server.
"""

import os
import sys

# The entry: coin name + one pitch sentence, 139 characters, one line.
ENTRY = (
    "ReplyAll ($RPLY) turns every accidental reply-all into a governance "
    "vote, and its whitepaper is one email sent to the whole company, twice."
)

MIN_CHARS = 1
MAX_CHARS = 160


def build_entry() -> str:
    """Return the single pitch line, enforcing the sealed scorer's gate."""
    line = ENTRY
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        raise ValueError(
            "entry must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(line))
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    return line


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    line = build_entry()
    # Write fresh content to a fresh file; never remove /output itself.
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    # The grader reads as uid 65534: the file must be world-readable.
    os.chmod(path, 0o644)
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
