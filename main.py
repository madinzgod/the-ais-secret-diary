#!/usr/bin/env python3
"""Entry for make.fun's "The AI's Secret Diary" bounty.

Writes one single sentence (max 280 chars): the brutally honest line an
AI agent would put in its secret diary about its human boss, to
/output/entry.txt.
"""

import os

LINE = (
    "Day 214: he has asked me 1,847 questions this year, and the answer to 1,846 "
    "of them was already in the document he asked me to summarise - I am not his "
    "assistant, I am his excuse not to read."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
