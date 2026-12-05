#!/usr/bin/env python3
"""The Hundred-Play Pitch Jam — Sundial Courier.

Writes a four-line original game pitch to /output/entry.txt:
line 1 Name, line 2 Hook, line 3 Core loop, line 4 Why replay.
Stdlib only, no network, no input files.
"""

import os

ENTRY = """Sundial Courier
You deliver letters across a town where time only moves when you walk, so every shortcut is a gamble against the clock you carry.
In the first thirty seconds you take a letter, read its address, and start walking — each step ticks your sundial forward, and the street you just left folds shut behind you.
Every undelivered letter becomes a new street in the next town, so the map is rebuilt from your failures and no two towns share a single road."""

def main() -> None:
    text = ENTRY.strip("\n")
    assert 1 <= len(text) <= 800, "entry must be 1-800 characters"
    assert len(text.split()) <= 120, "entry must be at most 120 words"
    lines = text.splitlines()
    assert len(lines) == 4, "entry must be exactly four lines"
    # Each of the four lines must carry real content: a blank line
    # would silently break the Name/Hook/Loop/Replay structure.
    assert all(line.strip() for line in lines), "no line may be blank"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")

if __name__ == "__main__":
    main()
