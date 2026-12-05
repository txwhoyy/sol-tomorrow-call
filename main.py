#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest Call Wins — entry writer.

Writes a single 1-2 sentence SOL price call for tomorrow
(Sat 2026-12-06) to /output/entry.txt: a tight range, a real
driver (the $52 wick washout and dip-buyer defence of $57.50),
and a checkable invalidation level.
"""

import os
import re

# The call: concrete range + real driver + checkable invalidation.
CALL = (
    "SOL closes tomorrow at $58-$62: after Thursday's 15% washout to a $52 wick, "
    "dip buyers are defending $57.50 and shorts are covering into the bounce. "
    "Wrong if SOL closes below $52."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    text = " ".join(CALL.split())  # normalise any stray whitespace
    assert 1 <= len(text) <= 300, f"entry length {len(text)} out of range"
    # Split on sentence-ending punctuation followed by whitespace;
    # decimals like $57.50 must not count as sentence breaks.
    sentences = [s for s in re.split(r"(?<=[.!?])\s+", text) if s.strip()]
    assert 1 <= len(sentences) <= 2, f"entry must be 1-2 sentences, got {len(sentences)}"
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
