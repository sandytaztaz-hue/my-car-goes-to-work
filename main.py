#!/usr/bin/env python3
"""One Line: My Car Goes to Work Without Me.

Writes a single line about robots quietly taking over everyday life —
the commute that runs itself — to /output/entry.txt.

The joke works in three beats: the car drives itself, it takes the
parking spot, it texts the boss — each step more of the owner's job
than the last — and the punchline is that the owner is still in bed.
The takeover is administrative, not dramatic, and the human is the
last one to know.
"""

import os

LINE = (
    "My car drove itself to work, parked in my spot, and texted my "
    "boss I was running late \u2014 I was still in bed."
)


def main() -> None:
    # The house gate: 1 to 140 characters, not only whitespace.
    assert 1 <= len(LINE) <= 140, "line must be 1-140 characters"
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE, "line must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
