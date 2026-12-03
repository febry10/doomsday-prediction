#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction.

Writes one line to /output/entry.txt: the day the world ends, with a
short funny reason. The gate requires UTF-8 text of 1 to 200 characters,
not only white space, in a single line.
"""

import os

ENTRY = (
    "The world ends on January 1, 2031, when the universe's free trial "
    "expires and nobody has the card on file to renew it."
)


def main() -> None:
    # Self-check against the gate: 1-200 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 200, "entry outside the 1-200 character gate"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
