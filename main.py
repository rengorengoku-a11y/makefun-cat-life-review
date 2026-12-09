#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices entry.

Writes exactly one original line, in the cat's own voice, as plain UTF-8
text to entry.txt in the output directory: $MAKEFUN_OUTPUT_DIR when set
(local testing), otherwise /output, the path the competition gate reads.
Deterministic: the same line on every run, with no randomness, network,
clock, input, or dependencies beyond the Python 3 standard library.
"""

import os
from pathlib import Path

# The review runs through the human's money, hours and relationship, but
# the verdict turns on the one thing the cat actually values: the sill.
LINE = (
    "He pays extra rent for the flat with the sunny sill, works 70 hours "
    "to afford it, then lets his girlfriend fill it with plants; two "
    "stars — I forgive the career, not the sill."
)


def main() -> None:
    # Gate guard: one line, 1 to 199 characters, not only whitespace.
    assert 1 <= len(LINE) <= 199
    assert "\n" not in LINE and LINE.strip() == LINE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
