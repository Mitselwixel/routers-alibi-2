#!/usr/bin/env python3
"""The Router's Alibi — make.fun entry.

Writes a single comedic line, spoken in the voice of a WiFi router,
to /output/entry.txt. The line is the router's excuse for dropping the
connection at the worst possible moment: it did not crash, it resigned
the instant a job offer landed, mid-interview — because this house
needs better WiFi, and the router needs a better boss.
"""

import os

LINE = (
    "I didn't crash, I resigned \u2014 your job offer landed, so I quit "
    "mid-interview. This house needs better WiFi, and I need a better boss."
)


def main() -> None:
    line = LINE.strip()
    assert line, "line must not be empty or only whitespace"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    assert len(line) <= 140, f"line is {len(line)} chars, must be at most 140"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
