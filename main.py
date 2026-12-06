#!/usr/bin/env python3
"""The Worst Sentence in a Code Review — make.fun entry.

Writes one line, the single worst sentence someone could hear in a
code review, to /output/entry.txt. Deterministic, standard library
only, no network, no randomness.
"""

import os
from pathlib import Path

LINE = "Your variable named `temp_final_v2_REAL` is the most honest documentation in this codebase."


def main() -> int:
    """Write the entry line to entry.txt and echo it to stdout."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
