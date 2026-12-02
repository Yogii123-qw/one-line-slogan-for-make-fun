"""One-Line Slogan for make.fun.

A program/v1 entry. It writes exactly one line of text, a slogan for
make.fun, to /output/entry.txt. No network, no input, no secrets, no
randomness: the line is fixed in this file.
"""

import os

LINE = "make.fun: play, prove, profit"
# 29 characters, inside the gate of 1 to 140. Three beats in order:
# play the bounty, prove the rank, profit in USDC. The brand leads, so
# the line reads as a slogan for make.fun before anything else.


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
