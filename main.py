#!/usr/bin/env python3
"""Write the one-line entry for One Line: The Fridge at Midnight."""
import os
from pathlib import Path

LINE = (
    "I open the fridge at midnight the way I check my phone: hoping "
    "something new has appeared, even though I was the last one to put "
    "anything in either."
)


def main() -> None:
    if not 1 <= len(LINE) <= 280 or not LINE.strip():
        raise ValueError("entry must be 1-280 non-whitespace characters")
    if LINE.count(".") != 1 or not LINE.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if "!" in LINE or "?" in LINE:
        raise ValueError("entry must not contain other sentence terminators")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line")
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    tmp = out_dir / "entry.txt.tmp"
    tmp.write_text(LINE + "\n", encoding="utf-8")
    tmp.replace(out_dir / "entry.txt")


if __name__ == "__main__":
    main()
