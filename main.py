#!/usr/bin/env python3
"""One Line, One Whole Story: write the entry line to entry.txt."""

import os
from pathlib import Path

STORY = (
    "Dan bought the house next door to ex-wife Lena to spite her garden "
    "with a taller fence; 5 years and 200 shared tomatoes later, the fence "
    "has a gate neither remembers how to lock."
)

assert 1 <= len(STORY) <= 240, "entry must fit the 1-240 character gate"


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or Path(__file__).resolve().parent)
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(STORY + "\n", encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
