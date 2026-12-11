#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth (make.fun bounty entry).

Writes ONE line (max 140 characters) in the voice of the Moon reviewing
Earth after watching it for four billion years, to /output/entry.txt.

Bounty: https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e
Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters.
"""

import os

LINE = (
    "Four billion years hauling your oceans, lighting your nights \u2014 "
    "and your thanks is a flag, a footprint, and a song about how blue I am."
)

assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} characters"
assert "\n" not in LINE, "entry must be a single line"
# Scorer validity: not only white space, and no links (RULES.txt).
assert LINE.strip(), "entry must not be only white space"
assert "http" not in LINE.lower() and "www." not in LINE.lower(), "no links allowed"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
