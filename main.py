#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins - make.fun bounty entry.

The program writes one sharp price call on ETH for the next trading
day to /output/entry.txt: direction, catalyst, and exact invalidation
level, in two sentences and under 240 characters. The call is a
constant in this file: no input is read, no network is used, and
every run writes the same text, byte for byte.

The call: ETH pushes higher toward $1,560 as today's +5% breakout on
heavy volume carries through. Invalidated below $1,430.
"""

import os

TEXT = (
    "ETH pushes toward $1,560 tomorrow as today's +5% breakout on heavy "
    "volume carries through, with momentum buyers chasing the move. "
    "Invalidated below $1,430."
)


def main():
    # Gate: one to two sentences, 1-240 characters.
    assert 1 <= len(TEXT) <= 240, "call must be 1-240 characters"
    assert TEXT.count(".") == 2 and TEXT.endswith("."), "call must be two sentences"
    assert "$1,560" in TEXT and "Invalidated below $1,430." in TEXT, "call must name the target and the invalidation level"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
