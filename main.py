#!/usr/bin/env python3
"""Sincerely Not Sorry: A Housecat's One-Line Apology.

Writes one single sentence -- the housecat's shameless apology for knocking
a full cup of coffee onto the keyboard -- to <MAKEFUN_OUTPUT_DIR>/entry.txt.
"""
import os

LINE = "Your coffee was on my keyboard, so I returned it to its rightful place: everywhere."


def main():
    # The gate needs 1-200 chars of UTF-8 text, exactly one sentence.
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    assert LINE.count(".") == 1, "entry must be a single sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
