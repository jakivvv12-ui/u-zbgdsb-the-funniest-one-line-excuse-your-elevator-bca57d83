#!/usr/bin/env python3
"""Writes the one-line elevator excuse to entry.txt in the output dir."""

import os
from pathlib import Path

TEXT = (
    "I stopped between 6 and 7 because the kid from 7 licks my buttons, "
    "and even I have a hygiene policy."
)


def main() -> None:
    line = " ".join(TEXT.split())
    if not 1 <= len(line) <= 160:
        raise ValueError("entry must be 1-160 characters on one line")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
