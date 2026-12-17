#!/usr/bin/env python3
"""Write one overly honest administrative excuse for being late to work."""

import os
from pathlib import Path


EXCUSE = (
    "Sorry, I have to report myself: I opened a leave-home ticket, "
    "forgot to assign an owner, and it sat unclaimed in my own queue."
)
MAX_CHARS = 140


def main() -> None:
    if not 1 <= len(EXCUSE) <= MAX_CHARS:
        raise ValueError(f"excuse must be 1-{MAX_CHARS} characters")
    if "\n" in EXCUSE or "\r" in EXCUSE:
        raise ValueError("excuse must be a single line")
    if EXCUSE != EXCUSE.strip() or "  " in EXCUSE:
        raise ValueError("excuse must not have stray whitespace")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")
    print(EXCUSE)


if __name__ == "__main__":
    main()
