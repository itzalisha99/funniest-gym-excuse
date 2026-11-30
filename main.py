#!/usr/bin/env python3
"""Funniest Gym Excuse — writes the entry line to /output/entry.txt.

The line: the excuse is that the preparation ate the workout. An hour
spent curating the perfect gym playlist leaves nothing left for the gym
itself — the payoff lands on the last words, and every word is doing
work: one hour, one playlist, one tired excuse-maker.
"""

import os

LINE = "I spent an hour building the perfect gym playlist, and now I'm too tired to use it."


def validate(text):
    """Mirror the bounty gate: UTF-8 text, 1-200 chars, one line, not blank."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("entry must not be blank")
    if "\n" in text.rstrip("\n") or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text.rstrip("\n")) > 200:
        raise ValueError("entry exceeds 200 characters")
    text.encode("utf-8")
    return text


def main():
    entry = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry + "\n")
    # Read-back check: what landed on disk must be byte-identical to the line.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        if f.read() != entry + "\n":
            raise ValueError("read-back mismatch")


if __name__ == "__main__":
    main()
