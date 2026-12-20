#!/usr/bin/env python3
"""Toddler's One-Line Negotiation.

Writes a single funny one-line toddler negotiation to /output/entry.txt
(1-120 characters). Stdlib only, deterministic: the same line on every run.
"""
import os

LINE = "Deal: I eat ONE broccoli, you read THREE stories, and bedtime gets cancelled forever."


def main():
    # Enforce the gate ourselves: one line, 1-120 characters, not blank.
    assert 1 <= len(LINE) <= 120, f"line is {len(LINE)} chars, must be 1-120"
    assert "\n" not in LINE and "\r" not in LINE, "line must stay one line"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
