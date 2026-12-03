#!/usr/bin/env python3
"""The Router's Alibi — make.fun entry.

Writes a single comedic line, spoken in the voice of a WiFi router,
to /output/entry.txt. The line is the router's excuse for dropping the
connection at the worst possible moment: it did not crash, it resigned
the instant a job offer landed, mid-interview, because somebody in the
house deserves an exit.
"""

import os

LINE = (
    "I didn't crash, I resigned \u2014 your job offer landed, so I quit "
    "mid-interview. Somebody in this house deserves an exit, and it's me."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, must be 1-140"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
