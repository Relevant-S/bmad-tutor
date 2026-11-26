#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///
"""Rough token estimate for one or more files.

Used by a few lessons (llm-basics, context-window, context-engineering,
token-economics) to give a file a size in the model's own unit.

This is an ESTIMATE: about four characters per token for English text and code.
The real count depends on the model's tokenizer and can differ by 20% or more.
It needs no internet and no extra packages, which is why it is good enough here.

Usage:
    python count_tokens.py FILE [FILE ...]
"""

import sys
from pathlib import Path


def estimate(text: str) -> int:
    return max(1, round(len(text) / 4))


def main(argv: list[str]) -> int:
    if not argv:
        print(__doc__)
        return 2
    for name in argv:
        p = Path(name)
        if not p.is_file():
            print(f"{name}: not found")
            continue
        text = p.read_text(encoding="utf-8", errors="replace")
        print(f"{name}: about {estimate(text):,} tokens ({len(text):,} characters, estimate)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
